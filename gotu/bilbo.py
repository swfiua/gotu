"""I am exploring the python project bilby.

This is Bilbo Bilby, boldly going where no astrophysicist has gone before.

`bilby`_ takes priors and waveforms and calculates odds.

It is a general Bayesian inference library primarily designed for
inference of compact binary coalescence events in interferometric
data.  This `bilby paper`_ is an excellent guide.

Armed with Bilby it is just necessary to specify prior distributions
for parameters and a function that takes those parameters and creates
the waveform given the parameters.

Bilby also allows for a parameter conversion function to be applied to
the sample before calling the waveform generator.

.. _bilby paper: https://arxiv.org/pdf/1811.02042
.. _bilby: https://pypi.org/project/bilby/


2026/08/17
==========

The last update turned out to be a partial blind alley, but has lead
to much progress.

The big news is that my waves are close enough to the observations
that the bilby hill-climb is working.  As I write this it my laptop
fan is whirring as bilby works on GW170817.

I now have a model that I think I believe and the exciting bit is that
it could be little red dots that JWST seeing.  The full story is a
little complex, so here goes.

First imaging a Little Red Dot in the distant universe.  Let's say it
has a companion of roughly similar mass, as many little red dots seem
to do.

At the centre of each a mass of a few tens of thousands of solar
masses.   A few rotations per second.

The angular momentum of the two masses carves out a Kerr shaped ripple
in space time, which propogates at the speed of light.

Or rather, to the extent that the body has angular momentum, modulo
the oscillations of the universe, it carves out a Kerr shaped ripple
in space time.

It turns out this is critical to the model developed here, as well as
the argument that black holes do not merge.

The Kerr metric penalty that bodies pay for rotating also applies to
the universe.  If a body does not follow the rotation of the universe
then it is given a small nudge in the direction of the universe.

In essence it becomes quantum entangled with the universe itself, to
the extent it is able to do so.  It is also this entanglement that
gives rise to the force of gravity itself, the curvature of space
time.

[quantum information universe]

Now imagine the wave front of the wave, as an object approaches
through curved space time.  I like to think of it as a wave
approaching a long beach at a slight angle.  It breaks along it's full
length at almost the same time.

The wave rises quickly, in a few seconds assumin the arrival's
schwartzchild radius is of the order of seconds.

The initial gap between waves is also this order, but as the waves get
larger the frequency drops due to the approach of the black hole
(specifically, length contraction due to the intense gravitational
field).




2026/08/12
==========

We just has a partial solar eclipse.  Not much of the sun was occluded
where I was, but the wildlife and my cat Piri, very much felt it.

Piri was agitated at the start, eventually settled as all the animal
life went silent, then towards the end came to me, but faced the Sun
which meant he appeart to be looking at the fence in front of him.

It was then I realised a problem with my current implmentation of the
waveform generator.  I use the Schwartzchild radius as both the
amplitude and wavelength of the signal.  I believe it makes much more
sense to use the radius of the Eddington sphere for the wavelength.

Further, the Eddington radius can be calculated if we know the
redshift of the source.  This will tie everything together, including
estimates of any associated gamma-ray bursts.

I suspect the objects we are seeing are high redshift, so the
Eddington radius will actually be close to the Schwartzchild radius.

Nonetheless, the period of rotation of the object is likely to be less
than a maximally spinning black hole.


2026/07/03
==========

The inspiral phase is still causing some headaches.  This caused me to
explore the calculations for the merging black hole waveforms.

This leads to the world of post-Newtonian gravity and approximations to General Relativity.

In the arriving galaxy model there are some adjustments we need to
make, compared to merging black holes:

* the arrivals are all at the Hubble distance, they are just entering our visible universe.

* they arrive at extreme blueshift, rather than the redshift of the distant black hole mergers.

* no black holes are merging, rather the wavefront arrives like a tsunami

The wavefront has the essential 1/r**3 shape of the Kerr metric, but
this is distorted due to the curvature of space time.

The switch from redshift to blueshift means that a. the masses have to
be proportionately larger to create a wave of the same frequency.
After taking acount in the change from redshift to blueshift and the
change in distance, we get a signal many orders of magnitude larger.

This is what we would get if two black holes just happened to merge as
they entered our visible universe, but that is not what is happening.

Remember, black holes do not merge in this story.

We can however compare the Kerr wave that the black holes in the
merger would make, to the wave detected.  This will give a scale
factor to apply to convert from one to the other.


2026/03/27
==========

I am now at the point where I just have to generate waveforms given priors.

It may just be my choice of units that is causing me trouble.

We are interested in the first few seconds of a new arrival.

It turns out that the distribution of events that occur is strongly
biased to ones whose blue-shift time is short compared to the Hubble time.

The larger phi, the shorter the blue shift time.  So is there any
limit to how large phi can be?

Rourke argued that the low level wobbles of spacetime mean no light
can travel more than a certain distance, a handful of Hubbble times,
before being thoroughly diverted from it's original direction.

A second 2e-18 times the Hubble time, which is 1 in my units.

At the same time, when an object initially appears it is infitely blue shifted.

Actual gamma-ray bursts are powerful, but not infinite.  The burst associated with
GW20170817 is a good example.

There were observations in ultra-violet (15 hours), x-ray (9 days rising to a peak at 150 days)

In short, there is sufficient data to fit a phi/theta model that gives the blueshift over time of
a new arrival.

It is also necessary to take into account that galaxy's are energetic
in different frequency bands, for instance, glowing in the infrared,
which might appear as ultra-violet, soon after the arrival.

150 days is around 1e-11 Hubble times.

One observation is that we do not see very short gamma-ray bursts.
These would be associated with very large phi, huge hyperbolic
rotations.  The same wobbles in space time may limit the size of
rotation that is possible.

For the inspiral, it is necessary to take account of how theta and phi
affect distances from the source.

Now suppose we detect the front of the Kerr wave-front at t*.  A short
time, dt, afterwards, the source will have moved a distance x'.

In the inspiral we are only interested within some multiple of the
Schwartzchild radius of the source, and this will be small compared to
the size of the universe.  To a first approximation all objects near
the source will have moved x' closer.

Turning this around, a time dt before the event peak we will see the
Kerr wave at distance x' from the source.

The second problem to deal with is figure out the amplitude of wave we
should expect.

There is a limit to how far a wave can travel before being thouroughly
diverted from its original direction.  This limit is why the cosmic
microwave background is not brighter.

The CMB is around 45 times brighter than you would expect from all the
energy from galaxies within the visible universe.  Rourke suggests
this indicates light cannot travel more than a handful of Hubble
distance before being diverted from its original direction.

This will place a cap on the actual energy received.

2026/08/04
==========

A story with no beginning.
A time and a place when everything started?

Currently going round in circles working on the waveforms for incoming objects.

Whilst plotting potential ringdown plots I noticed a peculiar
discontinuity in the curves, which has lead me back to the
Spiral.uoft() method and a closer look at the formulae I am using for
uoft().

I recall that originally I thought there may be no such formula, and
the code used a solver instead.  I thought I tested the new version
against the solver, but I need to re-check.

2026/06/05
==========

Lots of thrashing around with the ringdown and inspirals.

I am now happy with the ringdown and back to thinking about inspirals.

I have added a *maxage* to the prior to model Rourke's idea that the
intensity of arrivals is reduced because light (and gravitational waves).

This in effect gives a maximum blue-shift for the new arrival.

Now, for the inspiral the whole wavefront arrives with this blue-shift.

I had been thinking that the theta and phi are what give rise to the
interesting modulations in the inspiral, it is not just a simple
1/r**3 curve.

The wavefront is the sum of contributions from all masses in the
system.

A solution is to add a second mass to the model and then the curve
is the combination of the two.

Presumably the ratios of the masses that produce the best match will
be the same as the ratio of masses of two merged black holes that
provide the best match in the merging black hole theory.

If this is the case it will speed up my model fitting!

Theta and phi may not be needed as Rourke notes that for a short time
after arrival t-t* = 1+z.

Now to fix up the code.

"""
import sys
from math import *
from blume import magic, farm
np = magic.np

from gotu.spiral import RandomPhi, Spiral

import bilby
from bilby.core.prior import (Prior, PriorDict, Constraint, WeightedDiscreteValues, Sine, Cosine,
                              Uniform, Normal, Exponential, PowerLaw, DeltaFunction, LogNormal)
from gwpy.timeseries import TimeSeries
from gwpy.signal.filter_design import bandpass, concatenate_zpks
from astropy import units as u, constants as c
from astropy import table
from mpmath import mp, mpf
mp.dps = 50

from fitburst.utilities.bases import ReaderBaseClass
import h5py

import argparse

def find_r(galaxy, tdash, utest=-5., factor=1000):
    """

    tdash is tstar for a point r nearer than galaxy
    what is r at tdash?

    This is tricky, because u is infinite at tstar and near to tstar this
    leads to overflow problems.

    The larger phi, the smaller the blue shift period.

    At large phi, we run into overflow problems.

    r is also small compared to the size of the visible universe.

    This creates computational problems in studying the region of interest.

    We are interested in a short period of time, before and after tstar.

    Before tstar, we are seeing the building Kerr wave-front.

    We are interested in the first time a point a distance r from the centre
    becomes visible to us.

    We know this happens for some time tdash and a time udash in the emitter time.

    (-a * sinh(udash) * sinh(tdash)) + (d * (cosh(udash) - r) * cosh(tdash) = 1.

    
    """
    a = cosh(galaxy.phi)
    d = cos(galaxy.theta)

    umax = utest

    def f(r):
        value = (-a * sinh(umax) * sinh(tdash)) + (d * (cosh(umax) - r) * cosh(tdash) - 1.0)

        return value

    r = (factor * galaxy.schwartzchild() << u.lightyear).value

    while True:

        value = f(r)

        if value > 1.:
            r /= 2.
        if value < 0.:
            r *= 1.5
        print(r, f(r))
        if r > 1e50: break
        if r == 0.0: break


def doplot(xx, yy, title):

    magic.runner(adoplot(xx, yy, title))
                 

async def adoplot(xx, yy, title):

    ax = await magic.TheMagicRoundAbout.get()

    if ax is not None:
        
        ax.plot(xx, yy)
        ax.set_title(title)
        ax.show()

    await magic.asyncio.sleep(1)
    
def find_t_forz(galaxy, hubble_time, z, epsilon=1e-6):

    tstar = galaxy.tstar()
    tmin = tstar
    tb = galaxy.tb()
    tmax = tb + tmin

    while True:
        t = (tmax+tmin)/2
        zoft, xx = galaxy.zandx(t)
        #print(t-tstar, zoft)
        if abs(zoft-z) < epsilon:
            break
        #print(tb, tmax, tmin, zoft, z)
        if zoft > z:
            if tmax == t:
                print('tforz is tmax')
                break
            tmax = t
        else:
            if tmin == t:
                print('tforz is tmin')
                break
            tmin = t

        if tmax == tmin: break

    return t

async def tfortb_show(mintheta=0.001, maxtheta=.8, minphi=.5, maxphi=5., tb_factor=0.001,
                      minz=-0.999):

    width = height = 128
    tc = magic.TableCounts(title=f'z for tb * {tb_factor}',
        minx=mintheta, maxx=maxtheta, miny=minphi, maxy=maxphi,
        width=width, height=height, xname='theta', yname='phi',
        colorbar=True)
    
    tbtab = magic.TableCounts(title=f'blueshift time',
        minx=mintheta, maxx=maxtheta, miny=minphi, maxy=maxphi,
        width=width, height=height, xname='theta', yname='phi',
        colorbar=True)

    tabminz = magic.TableCounts(title=f't for {minz}',
        minx=mintheta, maxx=maxtheta, miny=minphi, maxy=maxphi,
        width=width, height=height, xname='theta', yname='phi',
        colorbar=True)

    thetas = np.linspace(mintheta, maxtheta, width)
    phis = np.linspace(minphi, maxphi, height)

    galaxy = Spiral()
    hubble_time = (galaxy.cosmo.cosmo.hubble_time << u.s).value

    for theta in thetas:
        for phi in phis:
            galaxy.theta = theta
            galaxy.phi = phi
            tb = galaxy.tb()
            z, x = galaxy.zandx(galaxy.tstar() + galaxy.tb() * tb_factor)
            tc.update([theta], [phi], 1/(1+z))
            tbtab.update([theta], [phi], tb)

            tminz = find_t_forz(galaxy, minz, hubble_time)
            tabminz.update([theta], [phi], tminz)

    await tc.show()
    await tbtab.show()
    await tabminz.show()

async def pow_show(theta=0.1, phi=5., powers=[0.5], tbfactor=1, samples=1000):

    ax = await magic.TheMagicRoundAbout.get()
    xax = await magic.TheMagicRoundAbout.get()
    lax = await magic.TheMagicRoundAbout.get()
    uax = await magic.TheMagicRoundAbout.get()
    for power in powers:
        atheta = acos(cos(theta)**power)
        aphi = acosh(cosh(phi)**power)
        print('theta/phi/atheta/aphi/power', theta, phi, atheta, aphi, power)
        galaxy = Spiral()
        hubble_time = (galaxy.cosmo.cosmo.hubble_time << u.s).value

        galaxy.theta = atheta
        galaxy.phi = aphi
        tb = galaxy.tb()
        tstar = galaxy.tstar()
        ttt = np.linspace(0., tb/tbfactor, samples+1)[1:]

        uuu = np.array([galaxy.uoft(tt+tstar) for tt in ttt])
        zzz = np.array([galaxy.zandx(tt+tstar)[0] for tt in ttt])
        xxx = np.array([galaxy.zandx(tt+tstar)[1] for tt in ttt])
        zdash = []
        for zz in zzz:
            if zz < 0:
                zz = 1/(1+zz)

            zdash.append(zz)
            
        lum = []
        for ix, zz in enumerate(zzz):
            xx = xxx[ix]
            lum.append(1/(xx*xx*(1+zz)*(1+zz)))

        ax.plot(ttt, np.clip(zdash, 0, 1000), label=f'phi={aphi:.4f} theta={atheta:.4f} tb={tb:6g}')
        xax.plot(ttt, np.clip(xxx, 0, 2.), label=f'phi={aphi:.4f} theta={atheta:.4f} tb={tb:.6g}')
        lax.plot(ttt, np.clip([mp.log10(lll) for lll in lum], 0, 15), label=f'phi={aphi:.4f} theta={atheta:.4f} tb={tb:.6g}')
        llum = np.array([log10(lll) for lll in lum]).clip(0, 15)
        dllum = llum[1:] - llum[0:-1]
        uax.plot(ttt[1:], np.clip(dllum, -1000, 1000), label=f'phi={aphi:.4f} theta={atheta:.4f} tb={tb:.6g}')

        
    xax.set_title('Distance v time')
    ax.set_title('zdash v time')
    lax.set_title('luminosity v time')
    uax.set_title('dlum v t')

    ax.legend()
    xax.legend()
    lax.legend()
    uax.legend()
    ax.show()
    xax.show()
    lax.show()
    uax.show()
    


class Sinh2(WeightedDiscreteValues):

    def __init__(self, name=None, maximum=None, minimum=None, n=10000):

        random_phi = RandomPhi(max_phi=maximum, min_phi=maximum, n=n)

        super().__init__(random_phi.values[1:], random_phi.counts, name=name)


def identity(arg):
    print(arg)
    return arg, None

class Bilbo(magic.Ball):

    def __init__(self, args):

        self.args = args

        self.galaxy = Spiral()
        self.waveform_arguments = {}
        self.time_marginalization = False
        self.phase_marginalization = False
        self.distance_marginalization = False

        self.conversion_function = None
        self.result_class = None

        self.showparms = False

        super().__init__()


    def load_ifos(self):
        """ Load the data base on the list of detectors """
        print('LOADING IFOS')
        logger = bilby.core.utils.logger
        args = self.args

        label = args.label
        outdir = args.outdir
        
        trigger_time = args.trigger_time or datasets.gps_time(label)

        # Note you can get trigger times using the gwosc package, e.g.:
        # > from gwosc import datasets
        # > datasets.event_gps("GW150914")
        detectors = args.detectors
        maximum_frequency = 512
        minimum_frequency = 20
        roll_off = 0.4  # Roll off duration of tukey window in seconds, default is 0.4s
        duration = args.duration  # Analysis segment duration
        post_trigger_duration = args.post_trigger_duration  # Time between trigger time and end of segment
        end_time = trigger_time + post_trigger_duration
        start_time = end_time - duration

        psd_duration = 32 * duration
        psd_start_time = start_time - psd_duration
        psd_end_time = start_time

        # We now use gwpy to obtain analysis and psd data and create the ifo_list
        ifo_list = bilby.gw.detector.InterferometerList([])
        form = '.hdf5'
        for det in detectors:
            ifo = bilby.gw.detector.get_empty_interferometer(det)

            filename = magic.Path(outdir, det + label + form)
            logger.info(f"looking for {filename}")
            if filename.exists():
                logger.info("Reading cached analysis data for ifo {}".format(det))
                data = TimeSeries.read(filename)
            else:
                logger.info("Downloading analysis data for ifo {}".format(det))
                data = TimeSeries.fetch_open_data(det, start_time, end_time)
                data.write(filename)
            ifo.strain_data.set_from_gwpy_timeseries(data)

            filename = magic.Path(outdir, det + label + 'psd' + form)
            if filename.exists():
                logger.info("Reading cached psd data for ifo {}".format(det))
                psd_data = TimeSeries.read(filename)
            else:
                logger.info("Downloading psd data for ifo {}".format(det))
                psd_data = TimeSeries.fetch_open_data(det, psd_start_time, psd_end_time)
                psd_data.write(filename)

            psd_alpha = 2 * roll_off / duration
            psd = psd_data.psd(
                fftlength=duration, overlap=0, window=("tukey", psd_alpha), method="median"
            )
            ifo.power_spectral_density = bilby.gw.detector.PowerSpectralDensity(
                frequency_array=psd.frequencies.value, psd_array=psd.value
            )
            ifo.maximum_frequency = maximum_frequency
            ifo.minimum_frequency = minimum_frequency
            ifo_list.append(ifo)

        logger.info("Saving data plots to {}".format(outdir))
        bilby.core.utils.check_directory_exists_and_if_not_mkdir(outdir)
        ifo_list.plot_data(outdir=outdir, label=label)

        return ifo_list

    async def start(self):

        print('running start')
        self.ifo_list = self.load_ifos()
        print('ifos:', self.ifo_list)
        if not hasattr(self, 'priors'):
            self.priors = self.load_priors()

        # In this step we define a `waveform_generator`. This is the object which
        # creates the frequency-domain strain. In this instance, we are using the
        # the Spiral source model. We also pass other parameters:
        # the waveform approximant and reference frequency and a parameter conversion
        # which allows us to sample in chirp mass and ratio rather than component mass
        ifo = self.ifo_list[0]
        self.waveform_generator = bilby.gw.WaveformGenerator(
            duration=ifo.duration, sampling_frequency=ifo.sampling_frequency, start_time=ifo.start_time,
            time_domain_source_model=self.tdsm,
            parameter_conversion=self.conversion,
        )

    def pre_run(self):

        # In this step, we define the likelihood. Here we use the standard likelihood
        # function, passing it the data and the waveform generator.
        # Note, phase_marginalization is formally invalid with a precessing waveform such as IMRPhenomPv2
        self.likelihood = bilby.gw.likelihood.GravitationalWaveTransient(
            self.ifo_list,
            self.waveform_generator,
            priors=self.priors,
            time_marginalization=self.time_marginalization,
            phase_marginalization=self.phase_marginalization,
            distance_marginalization=self.distance_marginalization,
        )

    def load_priors(self):
        
        # We now define the prior.
        # We have defined our prior distribution in a local file, GW150914.prior
        # The prior is printed to the terminal at run-time.
        # You can overwrite this using the syntax below in the file,
        # or choose a fixed value by just providing a float value as the prior.
        label = args.label
        trigger_time = args.trigger_time or datasets.gps_time(label)
        filename = magic.Path(label + ".prior")
        if filename.exists():
            priors = PriorDict(filename=filename.name)
        else:
            priors = PriorDict(dict(
                mass = LogNormal(name='mass', mu=1., sigma=0.3),
                #phi = Sinh2(name='phi', maximum=39., minimum=38.9999, n=1000),
                phi = Uniform(name='phi', maximum=42., minimum=38),
                theta =  Sine(name='theta', minimum=0.00001, maximum=0.001),
                #theta =  Uniform(name='theta',  minimum=1e-4, maximum=0.001),
                #theta =  0.001,
                dec =  Cosine(name='dec'),
                ra =  Uniform(name='ra', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                psi =  Uniform(name='psi', minimum=0, maximum=np.pi, boundary='periodic'),
                phase =  Uniform(name='phase', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                #logzboost =  Uniform(name='logzboost', minimum=0, maximum=17, boundary='periodic'),
                amax = Uniform(name='amax', minimum=-19, maximum=-17),
                baoperiod = DeltaFunction(name='baoperiod', peak=245e6),
                #baosize = Uniform(name='baosize', minimum=.0001, maximum=1.),
                baosize = DeltaFunction(name='baosize', peak=1.),
                baophase = Uniform(name='baophase', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                #fudge = Uniform(name='fudge', minimum=0, maximum=0., boundary='periodic'),
            ))

        # Add post trigger duration.  geocent_time + post_trigger_duration is end of inspiral
        priors["post_trigger_duration"] = DeltaFunction(
                peak=args.post_trigger_duration, name="post_trigger_duration",
            )

        # Add the geocent time prior if it is not already there
        if "geocent_time" not in priors:
            priors["geocent_time"] = Uniform(
                trigger_time - 0.1, trigger_time + 0.1, name="geocent_time",
                boundary='periodic'
            )

        return priors

    def conversion(self, priors):

        result = priors.copy()
        minz = result['amax'] = 10**priors['amax']
        mass = result['mass'] = 10**priors['mass']
        #result['fudge'] = 10**priors['fudge']

        galaxy = self.galaxy
        galaxy.set_mcent((mass * 3.0 * u.km << u.lyr).value)
        galaxy.phi = result['phi']
        galaxy.theta = result['theta']
        tstar = self.tstar1000(galaxy, minz-1)

        zandx = galaxy.zandx(tstar)
        result['distance'] = zandx[1]
 
        return result, ['distance']

    def tstar1000(self, galaxy, zz=-0.999):

        tstar = galaxy.tstar()

        tb = galaxy.tb()

        tguess = mpf(tb/2)
        offset = mpf(tguess/2)

        z, x = galaxy.zandx(tstar+tguess)

        zz = mpf(zz)
        count = 0
        try:
            while z != zz:
                #print(z, x, tb, tguess, offset)
                if z < zz:
                    tguess += offset
                else:
                    tguess -= offset
                offset /= 2
                z, x = galaxy.zandx(tstar+tguess)
                if offset == 0: break
                if count > 100: break
                count += 1
        except:
            print(z, zz, type(z), type(zz))

        return float(tstar + tguess)

    def tdsm(self,
            gtimes,
            geocent_time=None,
            mass=None,
            theta=None,
            phi=None,
            dec=None,
            ra=None,
            psi=None,
            phase=None,
            amax=None,
            baosize=None,
            baoperiod=None,
            baophase=None,
            post_trigger_duration=None):
        """Waveform generator

        If you are looking for the waveform generator, here you go!

        self.prior will have thr priors for the paramaters.  see load_prior

        this version assumes a single mass, in effect we are just
        modelling the chirp mass.  See Gandalf for more on this.

        dec, ra, and psi (not sure what psi is ???) are included
        because we are using the standard geometric model provided by
        Bilby, that deals with the geometry of the LIGO/VIRGO/KAGRA
        network.

        Now on to the new arrival model.

        Events are known to be strongly biassed to short blueshift
        period, these have very large phi.  For a given phi, the
        shortest blue shift periods have small theta.

        We are also interested in just the a few seconds of time, when
        the radius of curvature is of the order 1e18 seconds.

        The problem here is that the events we are seeing are
        for large (10-100) phi and there are numerical precision errors.

        This affects the calculation of z and x for the ringdown.

        Here the mpmath package comes to the rescue, with arbitrary
        precision floats, albeit with a performance hit.

        Now back to the actual model here.  self.lightcone() is worth
        exploring.  sorry about the async thing, but works good with
        blume.

        """

        # initialise some variables, begin by configuring self.galaxy, the new arrival.
        galaxy = self.galaxy
        galaxy.set_mcent((mass * 3.0 * u.km << u.lyr).value)
        galaxy.phi = phi
        galaxy.theta = theta
        scr = (galaxy.schwartzchild() << u.lightsecond).value
        hubble_time = (galaxy.cosmo.cosmo.hubble_time << u.s).value
        self.gtimes = gtimes
        #tstar = galaxy.tstar()

        # minz is actually z+1, the smaller, the higher the blueshift.
        minz = amax

        # use time for z = minz-1, as start of event - the idea here is using this to
        # model the fact that the wobbles of spacetime thermalise these waves, as they do light,
        # so that there is a maximum distance before waves are thoroughly diverted from their
        # original direction.
        tstar = self.tstar1000(galaxy, minz-1)

        # calculate some values based on theta/phi

        # we measure time in natural units c = G = H = 1
        ttt = (gtimes - gtimes[0]) / hubble_time

        # turn our times into their times, think of as the point u of their time, we see at t
        uuu = [galaxy.uoft(tstar + t) for t in ttt]

        # what is the z and x (distance) at this time?
        zandx = [galaxy.zandx(tstar+t, u) for t, u  in zip(ttt, uuu)]
        #print('amax minz', amax, minz, zandx[0])

        zzz = np.array([float(zx[0]) for zx in zandx])
        xxx = np.array([float(zx[1]) for zx in zandx])

        # amplitude of wave is inversely proportional to distance travelled squared
        ringdown = 1. /  (xxx*hubble_time)**2

        strain = np.zeros((len(ttt)))


        # theta relates to the geometry of the arrival. it is likely small so not much effect?
        tins = ttt[gtimes < geocent_time] * hubble_time / abs(cos(theta))

        # distance from event horizon in seconds
        uuu0 = np.array([float(uu.real - uuu[0].real) for uu in uuu]) * 2 * pi * hubble_time
        
        tins = tins[::-1]
        delta_t = tins[1] - tins[0]
        epsilon = 1e9

        radius = scr

        # gravitational length contraction near black hole this
        # increases the frequency as the event horizon approaches
        # enhancing the effect of blueshift.
        
        # kerr depends on distance from the black hole centre
        distance = tins+radius

        kerr = ((radius**4)/(distance**3.) * c.c).value

        last_wavelength = 0

        lc = np.sqrt(1-radius/(radius+tins+epsilon)) * minz

        wavelength = radius * lc 

        nins = len(tins)
        phases = np.zeros(nins)
        phases[0] = phase
        phases[1:] = delta_t / ((wavelength[0:-1]+wavelength[1:])*pi)
        phases = np.cumsum(phases)

        strain[:nins] = ringdown[0] * kerr[:nins] * np.sin(phases)
        
        rd = ringdown[:len(ringdown)-nins]
        uu = uuu0[:len(ringdown)-nins]

        strain[nins:] = rd * radius * c.c.value * np.sin(phase + (uu/radius))


        # add a universal wobble from the bao to the mix
        # 480 million years at minz
        baoperiod *= (minz * u.year << u.s).value / hubble_time
        #aosize = baoperiod / (2*pi)
        baosize -= scr
        if baosize > 0:
            baooffset = np.int64((baosize * np.sin(baophase+ttt/baoperiod))/delta_t)
            xbaooffset = np.int64((baosize * np.sin(pi+baophase+ttt/baoperiod))/delta_t)
            print(baoperiod, baosize)
            #print(magic.describe(baooffset))
            print('z distance=(Mlyr)', zandx[0][0], zandx[0][1] * self.galaxy.cosmo.hubble_distance << u.Mlyr)

            # need to pad strain with zeroes
            pre = abs(min(baooffset))
            picks = np.concat((np.zeros(pre, dtype=int),
                               strain,
                               np.zeros(max(baooffset), dtype=int)))

            strain = picks[baooffset+np.arange(len(strain))]
            xstrain = picks[xbaooffset+np.arange(len(strain))]
        else:
            xstrain = strain = strain * abs(baosize/scr)
        # Now apply sine wave of varying frequency to the strain 
        #strain = strain * np.sin((uu/wavelength) + phase)
        #kerr = np.concat((kerr, np.zeros(len(gtimes)-len(kerr))))
        #return dict(strain=strain, ringdown=ringdown, kerr=kerr,
        #            uuu=uuu, zzz=zzz, xxx=xxx)

        # maybe pass strain through a filter to remove low frequency noise.
        #fstrain = self.filter_strain(strain, (gtimes[-1]-gtimes[0])/len((gtimes)-1))
        
        #return dict(strain=strain, kerr=kerr, ringdown=ringdown)   #, fstrain=np.array(fstrain))
        return dict(plus=strain, cross=xstrain)

    def filter_strain(self, strain,  dt):

        ts = TimeSeries(strain, unit=u.s, dt=dt)

        zpks = bandpass(50, 500, self.ifo_list[0].strain_data.sampling_frequency)

        zpk = concatenate_zpks(zpks)

        return ts.filter(zpk, filtfilt=False)

    def hifi_zandx(self, ttt):
        """ Approximate zandx for large phi

        Take square root and look at ratio of tb
        """
        galaxy = self.galaxy
        phi = galaxy.phi
        theta = galaxy.theta
        tb = galaxy.tb()

        galaxy.phi = sqrt(phi)
        galaxy.theta = sqrt(theta)

        tb2 = galaxy.tb()

        print(tb2, tb, tb/tb2)

        # put original values back
        galaxy.phi = phi
        galaxy.theta = theta


    async def run(self):

        await self.show_waveforms()
        
    def runbilby(self):

        self.pre_run()
        
        logger = bilby.core.utils.logger
        args = self.args

        label = args.label + '_' + args.who
        outdir = args.outdir or label

        self.likelihood.label = label
        self.likelihood.outdir = outdir

        bcu = bilby.core.utils
        meta_data = dict()
        meta_data["likelihood"] = self.likelihood.meta_data
        meta_data["loaded_modules"] = bcu.loaded_modules_dict()
        meta_data["environment_packages"] = bcu.env_package_list(as_dataframe=True)
        meta_data["global_meta_data"] = bcu.global_meta_data


        # Finally, we run the sampler. This function takes the likelihood and prior
        # along with some options for how to do the sampling and how to save the data
        result = bilby.run_sampler(
            self.likelihood,
            self.priors,
            outdir=outdir,
            label=label,
            nlive=1000,
            check_point_delta_t=600,
            check_point_plot=True,
            npool=1,
            meta_data=meta_data,
            conversion_function=self.conversion_function,
            result_class=self.result_class)
        
        result.plot_corner()

        self.result = result

        return result


    async def show_waveforms(self):

        while True:

            sample = self.sample = self.sample_prior()

            parms = {k: v[0] for k,v in sample.items()}
            #print(parms)
            #print('wfg')
            #print(parms)   
            waveform = self.waveform = self.waveform_generator.time_domain_strain(parms)
            #print()
            for key in waveform.keys():
                ax = await self.get()

                ax.plot(self.waveform_generator.time_array, waveform[key])
                ax.set_title(key)
                ax.show()

            ax.meta.update(parms)
            if self.showparms:
                parms = self.waveform_generator._format_parameters(parms)
                self.put_nowait(sorted(parms.items()), 'help')
                
            await magic.sleep(self.sleep)

    def sample_prior(self):
        
        return self.priors.sample_subset(self.priors.keys(), size=1)
        
    async def oddity(self):

        theta = pi / 120
        phi = 12.
        
        t0 = 2e-5
        tmax = 3e-5

        sp = Spiral()
        sp.theta = theta
        sp.phi = phi

        a = cosh(phi)
        d = cos(theta)
        A = D = (a-d)/2
        B = C = (a+d)/2

        tt = np.linspace(t0, tmax, 1000)
        tstar = sp.tstar()
        T = np.exp(tt+tstar)
        square = C*D + ((1 - B*C - A*D) * T*T) + A * B * T*T*T*T
        num = T - [sqrt(x) for x in square]
        den = C - A * T*T
        U = num/den

        print('tstar, sqrt(C/A)', tstar, sqrt(C/A))

        await adoplot(tt, [sp.uoft(t+tstar) for t in tt], 't v u')
        await adoplot(tt, square, 't v square')
        await adoplot(tt, num, 't v num')
        await adoplot(tt, den, 't v den')
        await adoplot(tt, U, 't v U')

    async def lightcone(self):
        """ Visualise what the forward lightcone looks like.

        A cone with eobbles from the BAO.
        """

        ax = await self.get()

        ax.plot((0, 1), (0,1))
        #ax.plot((0, -1), (0, 1))

        xx = np.linspace(0, 1, 5000)

        wobble = np.sin(xx * 50)

        for amp in (0.01, 0.02, 0.05, 0.1):
            wob = wobble * amp
            ax.plot(xx+wob, xx-wob)
        
        #ax.plot(-xx, xx+wobble)

        ax.show()

class Sam(Bilbo):

    def __init__(self, args=None):

        super().__init__(args)

        self.time_marginalization = True
        self.phase_marginalization = False
        self.distance_marginalization = True

        self.conversion_function = bilby.gw.conversion.generate_all_bbh_parameters
        self.result_class = bilby.gw.result.CBCResult

        self.waveform_arguments = {
            "waveform_approximant": "IMRPhenomPv2",
            "reference_frequency": 50,
        }


    async def start(self):

        label = args.label
        outdir = args.outdir or label

        self.ifo_list = self.load_ifos()
        if not hasattr(self, 'priors'):
            self.priors = self.load_priors()

        # In this step we define a `waveform_generator`. This is the object which
        # creates the frequency-domain strain. In this instance, we are using the
        # the Spiral source model. We also pass other parameters:
        # the waveform approximant and reference frequency and a parameter conversion
        # which allows us to sample in chirp mass and ratio rather than component mass
        ifo = self.ifo_list[0]
        self.waveform_generator = bilby.gw.WaveformGenerator(
            duration=ifo.duration, sampling_frequency=ifo.sampling_frequency, start_time=ifo.start_time,
            frequency_domain_source_model=self.fdsm,
            parameter_conversion=self.conversion,
            waveform_arguments={
                "waveform_approximant": "IMRPhenomPv2",
                "reference_frequency": 50,
            },
        )

    def conversion(self, prior):
        
        return bilby.gw.conversion.convert_to_lal_binary_black_hole_parameters(prior)

    def fdsm(self,
             frequency_array=None,
             mass_1=None,
             mass_2=None,
             luminosity_distance=None,
             a_1=None,
             tilt_1=None,
             phi_12=None,
             a_2=None,
             tilt_2=None,
             phi_jl=None,
             theta_jn=None,
             phase=None, **kwargs):

        result = bilby.gw.source.lal_binary_black_hole(
            frequency_array, mass_1, mass_2, luminosity_distance, a_1, tilt_1,
            phi_12, a_2, tilt_2, phi_jl, theta_jn, phase, **kwargs)

        import pickle
        
        ofile = open('wave.pickle', 'wb')
        print('writing pickle')
        from bilby.core.utils import infft
        twave = infft(result['cross'], self.waveform_generator.sampling_frequency)
        pickle.dump(twave, ofile)
        ofile.close()

        return result

    def load_priors(self):
        label = args.label
        trigger_time = args.trigger_time or datasets.gps_time(label)
        filename = magic.Path(label + ".prior")
        if filename.exists():
            priors = PriorDict(filename=filename.name)
        else:
            priors = PriorDict(dict(
                chirp_mass = bilby.gw.prior.UniformInComponentsChirpMass(name='chirp_mass', minimum=25, maximum=35, unit='$M_{\\odot}$'),
                mass_ratio = bilby.gw.prior.UniformInComponentsMassRatio(name='mass_ratio', minimum=0.125, maximum=1),
                mass_1 = Constraint(name='mass_1', minimum=10, maximum=80),
                mass_2 = Constraint(name='mass_2', minimum=10, maximum=80),
                a_1 = Uniform(name='a_1', minimum=0, maximum=0.99),
                a_2 = Uniform(name='a_2', minimum=0, maximum=0.99),
                tilt_1 = Sine(name='tilt_1'),
                tilt_2 = Sine(name='tilt_2'),
                phi_12 = Uniform(name='phi_12', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                phi_jl = Uniform(name='phi_jl', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                luminosity_distance = PowerLaw(alpha=2, name='luminosity_distance', minimum=50, maximum=2000, unit='Mpc', latex_label='$d_L$'),
                dec =  Cosine(name='dec'),
                ra =  Uniform(name='ra', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                theta_jn =  Sine(name='theta_jn'),
                psi =  Uniform(name='psi', minimum=0, maximum=np.pi, boundary='periodic'),
                phase =  Uniform(name='phase', minimum=0, maximum=2 * np.pi, boundary='periodic'),
            ))

        # Add the geocent time prior if it is not already there
        if "geocent_time" not in priors:
            priors["geocent_time"] = Uniform(
                trigger_time - 0.1, trigger_time + 0.1, name="geocent_time",
                boundary='periodic'
            )

        return priors

class ChimeReader(ReaderBaseClass):

    def __init__(self, filename):
        # initialise superclass
        super().__init__()

        self.duration = None
        self.sampling_frequency = None
        self.start_time = None
        self.data = h5py.File(filename)

    def load_data(self):
        """
        Loads data from file into memory; to be defined by inheriting DataReader
        classes in backends/ subdirectory.

        Notes
        -----
        This method must define the following:
            self.data_full
            self.data_weights
            self.freqs
            self.times
            self.num_freq
            self.num_time
        """
        self.data_full 
        sys.exit("ERROR: load_data() must be defined for input data format!")

class Frodo(Bilbo):
    """Fast Radio Bursts

    These events have much in common with gamma-ray bursts.

    High energy events from all parts of the sky that are difficult to
    explain in conventional cosmology.

    What if we are seeing new arrivals in our visible universe?

    The signals arrive with 400MHz and then drop in frequency, over a short period of time,
    a fraction of a second or so.

    The late arrival of the lower frequencies is attributed to
    dispersion caused by interaction with ionised matter in the
    inter-galactic medium.

    This has been studied within the Milky Way and has been used as a measure of distance.

    Many FRBs have shown high dispersion, indicating they are of extra-galactic origin.

    Note that in the arriving object model the frequency starts high
    and then drops rapidly, so some of the dispersion is inherent to
    the signal.

    Regardless, we can try to fit the same model as for gravitational
    waves to the FRBs.  There is a good model for dispersion in the
    Milky Way, so we can factor that out before fitting.

    """
    def __init__(self, args=None):

        super().__init__(args)

    def get_data(self, name, filename):

        import requests
        url = f'https://www.canfar.net/storage/vault/file/AstroDataCitationDOI/CISTI.CANFAR/25.0066/data/dynamic_spectra/data/{name}_stokesi_dynamic_spectrum.h5'

        with filename.open('wb') as outfile:
            outfile.write(requests.get(url).content)

    def load_ifos(self):
        """ Load the data base on the list of detectors

        Have to figure out the details of the CHIME data.

        For now, use fitburst 
        """
        #return [dict(name='CHIME')]
        logger = bilby.core.utils.logger
        args = self.args

        label = args.label
        outdir = args.outdir
        
        trigger_time = args.trigger_time or datasets.gps_time(label)

        # Note you can get trigger times using the gwosc package, e.g.:
        # > from gwosc import datasets
        # > datasets.event_gps("GW150914")
        detectors = ['CHIME']
        maximum_frequency = 512
        minimum_frequency = 20
        roll_off = 0.4  # Roll off duration of tukey window in seconds, default is 0.4s
        duration = args.duration  # Analysis segment duration
        post_trigger_duration = args.post_trigger_duration  # Time between trigger time and end of segment
        end_time = trigger_time + post_trigger_duration
        start_time = end_time - duration

        psd_duration = 32 * duration
        psd_start_time = start_time - psd_duration
        psd_end_time = start_time

        form = '.hdf5'
        ifo_list = []
        for det in detectors:
            filename = magic.Path(outdir, det + label + form)
            logger.info(f"looking for {filename}")
            if not filename.exists():
                logger.info(f"Downloading analysis data for ifo {det} burst {label}")
                data = self.get_data(label, filename)

            ifo = ChimeReader(filename)
            logger.info(f"Reading cached analysis data for ifo {det} burst {label}")

            ifo_list.append(ifo)
            
        return ifo_list

class Gandalf(Bilbo):
    """Wizard to estimate Bilbo parameters given GWOSC event parameters

    The merging black-hole model aims to estimate the wave that angular momentum
    disappearing over the horizons of black holes makes in our visible universe.

    The arriving mass model gives new angular momentum entering our universe.

    The wavefront, shaped by the same Kerr metric.

    We expect them to look the same.

    We can use the parameters from GWSOC to constrain the parameter space
    in the arriving model.

    theta, phi and amax determine the distance of the body was when the burst arrived.

    so we can remove amax and use the arrival distance per theta, phi.


    the issue is whether there is any reason the distance of the event
    should match the distance for the black hole merger model.

    a more distant event will require a larger mass, and also the wave
    that is received will be redshifted.

    a nearer event will require a smaller mass, be less red-shifted
    and higher frequency.

    with the new arrival model, the wave is modulated by the BAO, but
    the amplitude of that modulation decreases with increasing mass.
    
    amax also modulates the frequency of the event, so an increase in
    mass will require a decrease in amax

    An increase in mass causes a reduction in the baosize experienced

    """

    def __init__(self, args=None):

        super().__init__(args)

    def load_priors(self):

        label = args.label
        trigger_time = args.trigger_time or datasets.gps_time(label)
        filename = magic.Path(label + ".prior")
        if filename.exists():
            priors = PriorDict(filename=filename.name)
        else:
            priors = PriorDict(dict(
                scale = Uniform(name='scale', minimum=1., maximum=6.),
                #phi = Sinh2(name='phi', maximum=39., minimum=38.9999, n=1000),
                phi = Uniform(name='phi', maximum=42., minimum=38),
                theta =  Sine(name='theta', maximum=0.001),
                #theta =  Uniform(name='theta',  minimum=1e-4, maximum=0.001),
                #theta =  0.001,
                dec =  Cosine(name='dec'),
                ra =  Uniform(name='ra', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                psi =  Uniform(name='psi', minimum=0, maximum=np.pi, boundary='periodic'),
                phase =  Uniform(name='phase', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                #logzboost =  Uniform(name='logzboost', minimum=0, maximum=17, boundary='periodic'),
                amax = Uniform(name='amax', minimum=-19, maximum=-17),
                baoperiod = DeltaFunction(name='baoperiod', peak=245e6),
                baosize = Uniform(name='baosize', minimum=.0001, maximum=1.),
                #baosize = DeltaFunction(name='baosize', peak=1.),
                baophase = Uniform(name='baophase', minimum=0, maximum=2 * np.pi, boundary='periodic'),
                #fudge = Uniform(name='fudge', minimum=0, maximum=0., boundary='periodic'),
            ))

        # Add post trigger duration.  geocent_time + post_trigger_duration is end of inspiral
        priors["post_trigger_duration"] = DeltaFunction(
                peak=args.post_trigger_duration, name="post_trigger_duration",
            )

        # Add the geocent time prior if it is not already there
        if "geocent_time" not in priors:
            priors["geocent_time"] = Uniform(
                trigger_time - 0.1, trigger_time + 0.1, name="geocent_time",
                boundary='periodic'
            )

        return priors

    def conversion(self, priors):

        result = priors.copy()

        parms = self.args.parameters

        redshift = parms['redshift']
        luminosity_distance = parms['luminosity_distance']
        chirp_mass = parms['chirp_mass_source']

        k = 10**result['scale']

        mass = k * chirp_mass

        minz = result['amax'] = 10**priors['amax']
        galaxy = self.galaxy
        galaxy.phi = result['phi']
        galaxy.theta = result['theta']
        tstar = self.tstar1000(galaxy, minz-1)

        zandx = galaxy.zandx(tstar)
        distance = result['distance'] = float(zandx[1])

        # use distance and scale to create mass
        cosmo = galaxy.cosmo.cosmo
        
        hd = (galaxy.cosmo.hubble_distance << u.Mpc).value
        factor = (distance * hd / luminosity_distance) 

        mass = factor * chirp_mass * k
        result['mass'] = mass
        galaxy.set_mcent((mass * 3.0 * u.km << u.lyr).value)
 
        return result, ['distance', 'mass', 'theta']



def get_args(args=None):

    if args is None:
        args = sys.argv[1:]

    parser = argparse.ArgumentParser()
    parser.add_argument('--events', default=None)
    parser.add_argument('--outdir', default='outdir')
    parser.add_argument('--label', default='GW150914')
    parser.add_argument('--trigger_time', type=float, default=1126259462.4)
    parser.add_argument('--post_trigger_duration', type=float, default=2.)
    parser.add_argument('--duration', type=float, default=4.)
    parser.add_argument('--detectors', nargs='+', default=["H1", "L1"])
    parser.add_argument('--who', choices=['gandalf', 'frodo', 'bilbo', 'sam'], default='gandalf')

    return parser.parse_args(args)


if __name__ == '__main__':

    from .gw150914 import View, read_csv, transdict
    args = get_args()

    name_field = 'name'
    time_field = 'gps'
    character = args.who.capitalize()

    if character == 'Frodo':
        name_field = 'tns_name'
        time_field = 'mjd_inf'
    
    if args.events:
        data = list(read_csv(open(args.events), sniff=1000))
        data = transdict(data)
        table = table.Table(data)
        for row in table:
            if args.label in row[name_field]:
                args.label = row[name_field]
                args.trigger_time = row[time_field]
                args.parameters = dict(row)
                break
        print(args)

    baggins = locals()[args.who.capitalize()]

    land = farm.Farm()

    land.add(baggins(args))
    farm.run(land)
