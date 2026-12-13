---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Proyectos Agua Potable Mi Agua III"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Describe la ubicación de proyectos sobre aprovechamiento de agua que existe en la cuenca del rio Yapacaní. - Proyecto MI AGUA III (2018)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/metadata.json"
    title: "Metadatos de geonode:proyectos_agua_potable_miagua_iii_05_03_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Proyectos Agua Potable Mi Agua III"
    alt_label:
      - "geonode:proyectos_agua_potable_miagua_iii_05_03_2018"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5813
      sha256: "e42ae75abb7baf0d649087b2490ecaa4601a0ab643c63227bb0c3f329ae5ce73"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4029
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21325
      sha256: "7ab3b7a57209b3a5d7c8b811c11a0605d21e3462eed87606923c342cffceec22"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.942972, -18.083095, -63.569937, -17.354022]
---

# Plan Director Cuenca Río Yapacaní – Proyectos Agua Potable Mi Agua III

PDCRY (Plan Director de la Cuenca Río Yapacaní). Describe la ubicación de proyectos sobre aprovechamiento de agua que existe en la cuenca del rio Yapacaní.
-	Proyecto MI AGUA III (2018)

## Ficha técnica

- **Capa original:** `geonode:proyectos_agua_potable_miagua_iii_05_03_2018`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.942972, -18.083095, -63.569937, -17.354022]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_iii_05_03_2018`).
[^metadata]: Metadatos de geonode:proyectos_agua_potable_miagua_iii_05_03_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_iii_05_03_2018/datapackage.json`).
