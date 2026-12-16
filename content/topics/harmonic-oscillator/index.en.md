---
title: "Harmonic oscillator"
description: "A spring and its sine wave"
tags: [differential equations]
order: 3
---

Pull a mass hanging on a spring away from equilibrium and let it go: it will bob up and down. Two laws determine this
motion:

- **Hooke's law:** the spring pulls the mass back towards equilibrium with a force proportional to the displacement:
  $F = -kx$;
- **Newton's second law:** $F = ma$, and acceleration is the second derivative of displacement: $a = x''$.

Together:

$$m x'' = -kx \qquad \text{or} \qquad x'' = -\omega^2 x, \quad \omega = \sqrt{\frac{k}{m}}$$

Here $x$ is the displacement of the mass from equilibrium, $k$ is the stiffness of the spring and $m$ is the mass.

## The solution

The functions whose second derivative is their own negative are sine and cosine. If the mass is released from its
highest point:

$$x = A\cos\omega t$$

$A$ is the **amplitude** (the largest displacement). Check: $x'' = -\omega^2 A\cos\omega t = -\omega^2 x$.

::manim{scene="SpringAndWave"}

In the video the height of the bobbing mass is recorded over time, and a cosine wave appears. The pink arrow is the
force: the farther the mass is from equilibrium, the stronger the pull back, and at equilibrium it is zero.

## The period

The time of one full oscillation is:

$$T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}}$$

Remarkably, the period **does not depend on the amplitude**: pull the mass a little or a lot, one oscillation takes the
same time. Making the mass $4$ times larger makes the period $2$ times longer. For example, with $m = 0.5$ kg and
$k = 50$ N/m we get $\omega = 10$ and $T \approx 0.63$ s.

## Energy

During the oscillation energy changes form: at the extreme points the mass stops and all the energy is stored in the
stretched spring; passing through equilibrium the mass is fastest and the energy has become energy of motion.

## Where it appears

A pendulum swinging through small angles obeys the same equation: $T = 2\pi\sqrt{\dfrac{l}{g}}$, and a $1$ m pendulum
has $T \approx 2$ s. Clock mechanisms, sound waves, oscillations in electric circuits and vibrations of molecules are
all described by the harmonic oscillator.
