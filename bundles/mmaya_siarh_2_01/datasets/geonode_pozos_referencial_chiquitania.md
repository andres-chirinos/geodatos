---
type: "Dataset"
title: "Pozos JICA Referencial"
description: "Pozos JICA Chiquitania"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/metadata.json"
    title: "Metadatos de geonode:pozos_referencial_chiquitania en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos JICA Referencial"
    alt_label:
      - "geonode:pozos_referencial_chiquitania"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22278
      sha256: "7fd94fca0407e6325a99df4d598b3449f4df996de5d5615cbfac3d26de62b451"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 105568
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45456
      sha256: "79892a42b3e04fe9f13f6d5505f6e17144bb6c891e4736477f3958f082edfa35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.95766, -20.26126, -57.75248, -15.13544]
---

# Pozos JICA Referencial

Pozos JICA Chiquitania

## Ficha técnica

- **Capa original:** `geonode:pozos_referencial_chiquitania`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 224
- **Extensión WGS84:** `[-64.95766, -20.26126, -57.75248, -15.13544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_referencial_chiquitania`).
[^metadata]: Metadatos de geonode:pozos_referencial_chiquitania en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_referencial_chiquitania/datapackage.json`).
