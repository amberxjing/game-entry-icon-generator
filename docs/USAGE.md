# User Guide

This guide is written from the user's point of view: what to ask, what the skill will confirm, and what output to expect.

## What You Can Ask For

Use this skill when you need a set of mobile game entry icons for areas such as:

- Game marketplace king-kong entries.
- Account or character trading entries.
- Recharge, activity, inventory, favorites, order, support, and ranking entries.
- Icons that should match a specific game style without copying official assets.

The skill is best for small-to-medium icon sets, usually 2-12 icons.

## Best Prompt Format

Copy this format and replace the fields:

```text
Use $game-entry-icon-generator.

Game: 萤火突击
Entries: 购买角色、我的收藏、出售角色、我的出售、角色转移、游戏充值
Style: 偏战术、金属、65px可读、低细节、简单精致，不要太复杂
Shape: 圆角正方形
Size: 160x160 PNG，但按约65x65展示效果设计
```

If you have reference images, attach them and say:

```text
Use the attached screenshots as the style reference. Keep the icons simple and readable at about 65x65 display size.
```

## Minimal Prompt

If you want the skill to handle defaults, provide only:

```text
Use $game-entry-icon-generator.
Game: 游戏名称
Entries: 入口1、入口2、入口3、入口4
```

The skill will then confirm the visual direction and symbol mapping before generation.

## What The Skill Will Ask You

Before generation, the skill should confirm three things:

1. Game and entry labels.
2. Game style direction.
3. Entry imagery and unified icon shape.

Example confirmation:

```text
我会按这个方向做：战术金属 UI、低细节、暗色底、清晰大主体。这个游戏风格确认吗？
```

Example symbol mapping confirmation:

```text
入口图像我先这样映射：购买角色=角色牌/购物标记，我的收藏=星标收藏盒，出售角色=价格标签/角色牌；统一外形=圆角正方形。确认吗？
```

## What You Will Receive

Normally, you should receive:

- Individual PNG files named after each entry label.
- A `preview.png` contact sheet.
- A `preview_65.png` contact sheet for real-size QA.
- The generated grid sheet if it is useful for review.
- A short summary of the locked generation settings.

Default output:

```text
160x160 PNG
65px简单精致
batch grid generation + local slicing
```

## Good Request Examples

### Tactical Game Marketplace

```text
Use $game-entry-icon-generator.
Game: 萤火突击
Entries: 购买角色、出售角色、我的收藏、我的出售、游戏充值
Style: 战术写实感，但图标要简单精致，65px下能看清，主体大，少细节，暗色金属质感
Shape: 圆角正方形
```

### Fantasy MOBA Entries

```text
Use $game-entry-icon-generator.
Game: 王者荣耀
Entries: 购买英雄、我的收藏、出售账号、充值特惠、活动福利
Style: 蓝金幻想 UI，65px可读，精致但不要复杂，不要官方英雄脸
Shape: 徽章
```

### Using Screenshots As Style Reference

```text
Use $game-entry-icon-generator.
Use these attached screenshots as the style reference.
Entries: 背包、交易记录、客服、排行、活动
Keep all icons simple, same shape, no embedded text.
```

## How To Ask For Revisions

Be specific about the failure:

```text
这组太复杂了，按65px展示效果重做，减少纹理和粒子，主体放大。
```

```text
购买角色和出售角色太像了。购买角色改成角色卡加购物袋，出售角色改成货架加价格标签。
```

```text
边框太厚，中心图形太小。边框压到 8% 以内，主体占更大，按 preview_65.png 判断。
```

```text
整体风格对了，只重生成“我的收藏”和“游戏充值”。
```

## What This Skill Should Avoid

- It should not copy official game logos, characters, UI screenshots, or exact game icons.
- It should not generate a single sample first unless you explicitly ask for a sample.
- It should not make every icon the same badge with a tiny different corner mark.
- It should not add text labels inside the icons unless you request that.
- It should not overload the icon with particles, crystals, ribbons, scratches, runes, or tiny texture details.
- It should not use details that only look clear in the 160px export but blur in the 65px preview.

## Add Images To The README

When you have finished outputs, place them under `examples/<game-slug>/` and update the example table in `README.md`.

Current sample files:

```text
examples/lost-light/preview.png
examples/onmyoji/preview.png
```

Use a direct image or a preview table in `README.md`:

```markdown
| Game Style | Preview |
|---|---|
| Lost Light / 萤火突击 | <img src="examples/lost-light/preview.png" width="320" alt="Lost Light style game entry icons"> |
| Onmyoji / 阴阳师 | <img src="examples/onmyoji/preview.png" width="320" alt="Onmyoji style game entry icons"> |
```
