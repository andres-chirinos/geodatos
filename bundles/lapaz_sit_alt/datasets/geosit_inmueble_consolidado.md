---
type: "Dataset"
title: "Inmuebles consolidado SITv3 y SITv2"
description: "Ubicacion de inmuebles del SITv3 y SITv2"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/metadata.json"
    title: "Metadatos de geosit:inmueble_consolidado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inmuebles consolidado SITv3 y SITv2"
    alt_label:
      - "geosit:inmueble_consolidado"
      - "geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6306235
      sha256: "63f7ceaeb439f8f31b0718d2b9605f21e5405eb1a0ce8cb1fc6cf624dfa95159"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53317721
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 991612
      sha256: "f269fee8599ece77f7caba440764de271904bd7f98f81a0b38276ec091f381e6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173728, -16.634783, -67.903048, -15.975648]
---

# Inmuebles consolidado SITv3 y SITv2

Ubicacion de inmuebles del SITv3 y SITv2

## Ficha técnica

- **Capa original:** `geosit:inmueble_consolidado`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.173728, -16.634783, -67.903048, -15.975648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado`).
[^metadata]: Metadatos de geosit:inmueble_consolidado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado/datapackage.json`).
