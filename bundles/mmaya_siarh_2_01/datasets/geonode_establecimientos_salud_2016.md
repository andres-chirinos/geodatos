---
type: "Dataset"
title: "Establecimientos Salud"
description: "Ubicación de establecimientos de salud al 2016"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/metadata.json"
    title: "Metadatos de geonode:establecimientos_salud_2016_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos Salud"
    alt_label:
      - "geonode:establecimientos_salud_2016_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 139865
      sha256: "33b4c3fc6e665d74433da86cc80e6dcb2958dab3748934ae5442b9810fdce397"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1215306
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90244
      sha256: "008e4363212662eba6f0b96975dc154d6d785bd0fd4d41faff9ec382072139a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569824, -22.852826, -57.71275, -10.015206]
---

# Establecimientos Salud

Ubicación de establecimientos de salud al 2016

## Ficha técnica

- **Capa original:** `geonode:establecimientos_salud_2016_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3241
- **Extensión WGS84:** `[-69.569824, -22.852826, -57.71275, -10.015206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_2016`).
[^metadata]: Metadatos de geonode:establecimientos_salud_2016_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_2016/datapackage.json`).
