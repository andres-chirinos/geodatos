---
type: "Dataset"
title: "Pozos MDRyT"
description: "Ubicacion de pozos Ministerio de Desarrollo Rural y Tierras, Programa Pozos"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/metadata.json"
    title: "Metadatos de geonode:pozos_mdryt_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos MDRyT"
    alt_label:
      - "geonode:pozos_mdryt_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4470
      sha256: "313ac3a7fa161413a5159eb8413d991889ed4ac64d56ff085b10b6c1ce6d11f7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7204
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24693
      sha256: "90f46a950b4845cc8fb32827ecbd7c6cbd6a914d43f64320317a164e5ace5733"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.027701, -16.764979, -60.965811, -15.166193]
---

# Pozos MDRyT

Ubicacion de pozos Ministerio de Desarrollo Rural y Tierras, Programa Pozos

## Ficha técnica

- **Capa original:** `geonode:pozos_mdryt_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-62.027701, -16.764979, -60.965811, -15.166193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_mdryt`).
[^metadata]: Metadatos de geonode:pozos_mdryt_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_mdryt/datapackage.json`).
