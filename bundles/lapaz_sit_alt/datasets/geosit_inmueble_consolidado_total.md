---
type: "Dataset"
title: "Ubicacion inmuebles total"
description: "Ubicacion inmuebles ATM + Catastro"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/metadata.json"
    title: "Metadatos de geosit:inmueble_consolidado_total en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicacion inmuebles total"
    alt_label:
      - "geosit:inmueble_consolidado_total"
      - "geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6228895
      sha256: "0044830bc55b9129ffef89d7d8c270b9ed4d527a7a9cccf8d63f19290a17db46"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55313548
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 957523
      sha256: "c6a638d3a0900c4384fbd20b5614901ae9dfe0a91f4229561bf34892dde26c0f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.173728, -16.634783, -67.928303, -15.975648]
---

# Ubicacion inmuebles total

Ubicacion inmuebles ATM + Catastro

## Ficha técnica

- **Capa original:** `geosit:inmueble_consolidado_total`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.173728, -16.634783, -67.928303, -15.975648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_inmueble_consolidado_total`).
[^metadata]: Metadatos de geosit:inmueble_consolidado_total en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_inmueble_consolidado_total/datapackage.json`).
