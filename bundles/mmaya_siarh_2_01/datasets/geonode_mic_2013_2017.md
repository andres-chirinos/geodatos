---
type: "Dataset"
title: "Proyectos MIC 2013 - 2017 (PNC II)"
description: "Proyectos de Manejo Integral de Cuencas (MIC) entre las gestiones 2013 - 2017, en el marco del Plan Nacional de Cuencas (PNC)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/metadata.json"
    title: "Metadatos de geonode:mic_2013_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos MIC 2013 - 2017 (PNC II)"
    alt_label:
      - "geonode:mic_2013_2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1157171
      sha256: "df5c0c4bb7b0805ce7350f3317b136367bd69eb4a5c23adfca8531ce5250cc60"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2466960
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 69945
      sha256: "716c86b810768bbb69065b9482bd4e4ba4d8cd3ac89639c8ca06a48caa23abcd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.287849, -22.077366, -63.57443, -10.76544]
---

# Proyectos MIC 2013 - 2017 (PNC II)

Proyectos de Manejo Integral de Cuencas (MIC) entre las gestiones 2013 - 2017, en el marco del Plan Nacional de Cuencas (PNC)

## Ficha técnica

- **Capa original:** `geonode:mic_2013_2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-69.287849, -22.077366, -63.57443, -10.76544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_2013_2017`).
[^metadata]: Metadatos de geonode:mic_2013_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2013_2017/datapackage.json`).
