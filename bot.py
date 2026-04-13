import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

user_data = {}

roles = {
    # ── 선 (LIGHT) ──────────────────────────────────────────

    # 💠 내향 + 귀여움
    ("D", "M", "good", "cute"):    "정령사",
    ("D", "F", "good", "cute"):    "달빛 세이지",
    ("S", "M", "good", "cute"):    "정령",
    ("S", "F", "good", "cute"):    "별빛 요정",

    # 🛡 보호
    ("D", "M", "good", "protect"): "성기사",
    ("D", "F", "good", "protect"): "백마도사",
    ("S", "M", "good", "protect"): "가디언",
    ("S", "F", "good", "protect"): "성녀",

    # ✨ 매력
    ("D", "M", "good", "charm"):   "소버린",
    ("D", "F", "good", "charm"):   "여제",
    ("S", "M", "good", "charm"):   "엘프",
    ("S", "F", "good", "charm"):   "프린세스",

    # 🌪 자유 / 도발
    ("D", "M", "good", "free"):    "망나니",
    ("D", "F", "good", "free"):    "무녀",
    ("S", "M", "good", "free"):    "제스터",
    ("S", "F", "good", "free"):    "님프",

    # ── 악 (DARK) ──────────────────────────────────────────

    # 💀 내향 + 귀여움
    ("D", "M", "evil", "cute"):    "악마",
    ("D", "F", "evil", "cute"):    "크림슨 인형술사",
    ("S", "M", "evil", "cute"):    "아기 악마",
    ("S", "F", "evil", "cute"):    "아기 몽마",

    # 🛡 왜곡된 보호
    ("D", "M", "evil", "protect"): "흑기사",
    ("D", "F", "evil", "protect"): "헤이븐 위치",
    ("S", "M", "evil", "protect"): "사역마",
    ("S", "F", "evil", "protect"): "저주 인형",

    # 👑 타락 / 매력
    ("D", "M", "evil", "charm"):   "마왕",
    ("D", "F", "evil", "charm"):   "뱀파이어",
    ("S", "M", "evil", "charm"):   "인큐버스",
    ("S", "F", "evil", "charm"):   "서큐버스",

    # 🔥 자유 / 광기
    ("D", "M", "evil", "free"):    "전쟁 광전사",
    ("D", "F", "evil", "free"):    "흑마녀",
    ("S", "M", "evil", "free"):    "트릭스터",
    ("S", "F", "evil", "free"):    "다크 님프",
}


@bot.command()
async def 분류(ctx):
    user_data[ctx.author.id] = {}
    await ctx.author.send(
        "**👑**\n\n"
        "본인의 답변에 따라 역할이 정해집니다.\n\n"
        "1️⃣ 🔥 D — 돔\n"
        "2️⃣ 🌙 S — 섭"
    )


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    uid = message.author.id

    if isinstance(message.channel, discord.DMChannel):

        if uid not in user_data:
            await message.channel.send("!분류 먼저 입력해")
            return

        data = user_data[uid]

        # Step 1: D or S
        if "type" not in data:
            if message.content == "1":
                data["type"] = "D"
            elif message.content == "2":
                data["type"] = "S"
            else:
                await message.channel.send("1 또는 2를 입력해줘")
                return
            await message.channel.send(
                "**👤**\n\n"
                "당신의 성별.\n\n"
                "1️⃣ ♂ 남성\n"
                "2️⃣ ♀ 여성"
            )
            return

        # Step 2: Gender
        if "gender" not in data:
            if message.content == "1":
                data["gender"] = "M"
            elif message.content == "2":
                data["gender"] = "F"
            else:
                await message.channel.send("1 또는 2를 입력해줘")
                return
            await message.channel.send(
                "**⚔️ Choose Your Allegiance**\n\n"
                "당신에게 더 어울리는 진영을 선택하세요.\n\n"
                "1️⃣ 🌟 선 (LIGHT)\n"
                "2️⃣ 🌑 악 (DARK)"
            )
            return

        # Step 3: Alignment
        if "align" not in data:
            if message.content == "1":
                data["align"] = "good"
            elif message.content == "2":
                data["align"] = "evil"
            else:
                await message.channel.send("1 또는 2를 입력해줘")
                return
            await message.channel.send(
                "**❤️**\n\n"
                "당신의 사랑은 어떻게 나타나나요?\n\n"
                "1️⃣ 🌸 달달하고 포근함\n"
                "2️⃣ 🛡 의지되는 든든함\n"
                "3️⃣ 🔥 타오르는 강렬함\n"
                "4️⃣ 🌪 자유롭고 즐거움"
            )
            return

        # Step 4: Trait
        if "trait" not in data:
            traits = {"1": "cute", "2": "protect", "3": "charm", "4": "free"}
            if message.content not in traits:
                await message.channel.send("1, 2, 3, 4 중 하나를 입력해줘")
                return
            data["trait"] = traits[message.content]

            key = (data["type"], data["gender"], data["align"], data["trait"])
            role_name = roles.get(key, "미정")

            await message.channel.send(f"🎩 당신의 역할: **{role_name}**")

            # Assign role in server
            for guild in bot.guilds:
                member = guild.get_member(uid)
                if member:
                    role = discord.utils.get(guild.roles, name=role_name)
                    if role:
                        await member.add_roles(role)
                        await message.channel.send(f"✅ 서버에서 **{role_name}** 역할이 지급됐어!")
                    else:
                        await message.channel.send(f"⚠️ 서버에 **{role_name}** 역할이 없어. 서버 관리자에게 역할을 만들어달라고 해줘.")

            del user_data[uid]

    await bot.process_commands(message)


bot.run(os.environ["DISCORD_TOKEN"])
