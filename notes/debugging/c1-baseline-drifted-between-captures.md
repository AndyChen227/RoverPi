# A baseline from a different desk, and a "fixed object" that came and went

# 一个来自"另一张桌子"的对照，和一个时有时无的"固定物体"

**Date / 日期**: September 11, 2026
**Subsystem / 子系统**: RPLIDAR C1, angle-convention test
**Cost / 代价**: one comparison downgraded and one interpretation withdrawn, both
within the same session

---

## 🇬🇧 English

### What happened

To find where 0° points, captures were filtered to returns between 100 and 400 mm
and counted per 10° sector, then compared with and without a book near the rover.
Two separate mistakes were made along the way.

**1. The baseline was not a control.** The first "baseline" (nothing placed near
the rover) was taken about half an hour before the capture with a book 20 cm in
front. The book showed up clearly around 0°. But the baseline also had returns at
270°, 280°, 290° and 320° that the book capture did not have. Placing a book can only
**add** returns; returns that disappear mean something else in the scene changed.
Things near the rover had been moved in between without being recorded, so the
comparison could only say "probably", not "verified".

A back-to-back control fixed it: remove only the book, touch nothing else, capture
for 5 seconds. The whole 330°–30° block vanished, which established the result.

**2. Two agreeing captures were read as a fixed object.** Returns at 220–230° were
present in the book capture (8,020 and 2,017) and still present in the control
(109 and 20). Seen in two captures in a row, they were described as a fixed object
near the rover. In the very next capture (book on the left), 220° was empty, and the
86-point residue at 0° was gone too. Something that comes and goes is not fixed.

### The rules

- A control capture is only a control if it is taken **immediately** before or
  after the test capture, with **exactly one** change between them.
- Before trusting a difference, look for returns that **disappeared**. They are the
  signature of an uncontrolled change.
- "Present in two consecutive captures" is not "fixed". Call something fixed only
  after it survives a capture in which it had a reason to change, or after it has
  been physically identified.

### Still unexplained

The intermittent 220–230° returns and the small 0° residue were never identified.
Neither affects the angle-convention result, which rests on the back-to-back control.

---

## 🇨🇳 中文

### 发生了什么

为了找出 0° 朝哪边，把采集数据限制在 100–400 mm，按 10° 扇区计数，再对比车旁放书和不放书的情况。
过程中犯了两个不同的错误。

**1. "原样"其实不是对照组。** 第一次"原样"采集（车旁什么都不放）比正前方 20 cm 放书那次早了大约半小时。
书在 0° 附近很清楚地出现了。但原样数据里 270°、280°、290° 和 320° 也有回波，放书那次却没有。
放一本书只会**增加**回波；回波消失，说明场景里有别的东西变了。两次之间车旁的东西被挪动过，
却没有记录，所以这次对比只能说"很可能"，不能说"已验证"。

改做紧挨着的对照后问题解决：只拿走书，其他什么都不碰，录 5 秒。330°–30° 整段消失，结论得以确认。

**2. 两次采集都出现，就被当成了固定物体。** 220–230° 的回波在放书那次出现（8,020 和 2,017），
在对照那次仍然有（109 和 20）。因为连续两次都看到，就被描述为车旁有一个固定物体。结果紧接着的下一次
采集（书放左侧）里，220° 是空的，0° 那 86 个残留点也没了。时有时无的东西不是固定的。

### 规则

- 对照组只有在与实验组**紧挨着**录、并且两者之间**只改变一样东西**时，才算对照组。
- 相信某个差异之前，先找有没有**消失**的回波——那是场景发生了未受控变化的标志。
- "连续两次出现"不等于"固定"。只有当它在一次本来可能变化的采集里依然存在，或者已经实际找到是什么东西，
  才能称为固定。

### 仍未查明

时有时无的 220–230° 回波和 0° 处的少量残留，来源都没有查明。它们不影响角度约定的结论，
那个结论建立在紧挨着的对照采集上。
