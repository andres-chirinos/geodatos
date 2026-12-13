---
type: "Dataset"
title: "Proyectos Agua Potable (MiAgua)"
description: "Proyectos Agua Potable al 03/09/2018"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/metadata.json"
    title: "Metadatos de geonode:proy_ap_miagua_03092018_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Agua Potable (MiAgua)"
    alt_label:
      - "geonode:proy_ap_miagua_03092018_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 159405
      sha256: "d6678427eb2f5da498d23c04de107456e0e44f143c3351f2372e3c516832c5f6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1235823
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155986
      sha256: "579a37611de91121080b9ae233195b371e3b820b363494560af0aa284c8b3804"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567145, -22.732426, -57.794848, -9.884846]
---

# Proyectos Agua Potable (MiAgua)

Proyectos Agua Potable al 03/09/2018

## Ficha técnica

- **Capa original:** `geonode:proy_ap_miagua_03092018_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2253
- **Extensión WGS84:** `[-69.567145, -22.732426, -57.794848, -9.884846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_miagua_03092018`).
[^metadata]: Metadatos de geonode:proy_ap_miagua_03092018_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_miagua_03092018/datapackage.json`).
