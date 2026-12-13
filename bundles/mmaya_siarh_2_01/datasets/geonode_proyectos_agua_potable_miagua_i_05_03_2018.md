---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Proyectos Agua Potable Mi Agua I"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Describe la ubicación de proyectos sobre aprovechamiento de agua que existe en la cuenca del rio Yapacaní. - Proyecto MI AGUA I (2018)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/metadata.json"
    title: "Metadatos de geonode:proyectos_agua_potable_miagua_i_05_03_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Proyectos Agua Potable Mi Agua I"
    alt_label:
      - "geonode:proyectos_agua_potable_miagua_i_05_03_2018"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6167
      sha256: "5e9f1d1d277a764511b83c81e61e3f62ec535b4a1083d75035fe5554251edadb"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6418
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20446
      sha256: "9324f60fc98851d2ff59dfd9a560dd538ae667eebcdb62acc63617152f8516a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.025089, -18.403712, -63.533759, -17.289608]
---

# Plan Director Cuenca Río Yapacaní – Proyectos Agua Potable Mi Agua I

PDCRY (Plan Director de la Cuenca Río Yapacaní). Describe la ubicación de proyectos sobre aprovechamiento de agua que existe en la cuenca del rio Yapacaní.
-	Proyecto MI AGUA I (2018)

## Ficha técnica

- **Capa original:** `geonode:proyectos_agua_potable_miagua_i_05_03_2018`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-64.025089, -18.403712, -63.533759, -17.289608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_potable_miagua_i_05_03_2018`).
[^metadata]: Metadatos de geonode:proyectos_agua_potable_miagua_i_05_03_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_potable_miagua_i_05_03_2018/datapackage.json`).
