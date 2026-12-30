#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../source/src-v6/engine/pc_import/episode_runtime.c"
static NfhEpisodeRuntime st;static NfhGameplayEpisode d;static NfhPcScene sc;
static void setup(const char*ep,int stage,const char*base,const char*variant){
 char p[256];snprintf(p,sizeof p,"source/runtime_data/episodes/%s/gameplay.json",ep);assert(nfh_gameplay_load(p,&d));snprintf(p,sizeof p,"source/runtime_data/episodes/%s/scene.json",ep);assert(nfh_pc_scene_load(p,&sc));assert(nfh_runtime_init(&st,&d,&sc));
 st.gameplay_visuals=1;st.animate_doors=0;st.time_limit_on=0;st.hidden=1;st.peep_stage=stage;st.peep_wait=0;st.neighbor_room=named_room(&sc,base);
 int b=object_id(&d,base);assert(b>=0);if(variant){int v=object_id(&d,variant);assert(v>=0);st.active_object[b]=v;}
 NfhGpiPoint hp;assert(nfh_runtime_find_hotspot(&d,variant?variant:base,"neighbor",&hp)||nfh_runtime_find_hotspot(&d,base,"neighbor",&hp));st.neighbor_x=hp.x;st.neighbor_y=hp.y;
}
static int watch(const char*actor,const char*obj,int limit){
 for(int i=0;i<limit;i++){
 nfh_runtime_step(&st,&d,&sc,NFH_RT_NONE);
 if(st.neighbor_visual.left&&(!actor||!strcmp(st.neighbor_visual.actor,actor))&&(!obj||!strcmp(st.neighbor_visual.object_anim,obj))){printf("PASS %s %s/%s total=%d frame=%d score=%d\n",d.id,st.neighbor_visual.actor,st.neighbor_visual.object_anim,st.neighbor_visual.total,st.frame,st.score);return 1;}
 }fprintf(stderr,"MISS %s %s/%s stage=%d chain=%d wait=%d last=%s raw=%d\n",d.id,actor?actor:"*",obj?obj:"*",st.peep_stage,st.special_chain,st.peep_wait,st.last_action,st.raw_score);return 0;
}
int main(void){
 setup("level_pig",PIG_TEETH_TAKE,"bed/teeth_empty","bed/teeth_tabasco");assert(watch("spit_fire",NULL,1000));
 setup("level_pig",PIG_SLEEP,"bed/bed","bed/bed_pins");assert(watch("use_mid",NULL,1000));
 setup("level_barbecue",BBQ_TABLE_GIVE,"lir/table",NULL);st.active_object[object_id(&d,"lir/chair")]=object_id(&d,"lir/chair_pins");assert(watch("sit_scream",NULL,100));assert(watch("get_up",NULL,500));assert(watch("use_low",NULL,500));
 setup("level_suntan",SUN_CHAIR,"bal/foldingchair","bal/foldingchair_pins");st.active_object[object_id(&d,"bal/suncream")]=object_id(&d,"bal/suncream_sweet");assert(watch("inv","sunbath",100));assert(watch("use_low",NULL,500));assert(watch("inv","sunbath_cream",500));assert(watch("inv","beeattack",500));
 setup("level_suntan",SUN_COFFEE,"kit/coffeebox","kit/coffeebox_soil");assert(watch("drink_coffee_soil",NULL,1000));assert(watch("spit",NULL,500));
 setup("level_pie",PIE_CREAM,"kit/whippedcream","kit/foamcream");assert(watch("shavingfoam",NULL,100));assert(st.pending_foam);assert(watch("spit",NULL,10000));
 setup("level_DIY",DIY_HEATER,"kit/heater","kit/heater_hot");st.diy_heat_prepared=1;assert(watch("inv","vent",500));assert(!strcmp(st.neighbor_visual.object,"kit/heater_hot"));
 return 0;
}
