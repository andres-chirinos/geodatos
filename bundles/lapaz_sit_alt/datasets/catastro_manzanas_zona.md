---
type: "Dataset"
title: "catastromanzanas_zona_fl"
description: "Capa vectorial catastro:manzanas_zona de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/metadata.json"
    title: "Metadatos de catastro:manzanas_zona en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "catastromanzanas_zona_fl"
    alt_label:
      - "catastro:manzanas_zona"
      - "geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13575142
      sha256: "b774283b2f7d8d8d0af7c54e1e0285d8c36b417f51eca70c083237119cc92f92"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57262277
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1858228
      sha256: "9bc3a1c4e0e5b1aee125f8df5d1ca85018313d0e6456334f39f29bf2e6f1011c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170926, -16.608152, -67.656207, -15.667501]
---

# catastromanzanas_zona_fl

Capa vectorial catastro:manzanas_zona de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:manzanas_zona`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13151
- **Extensión WGS84:** `[-68.170926, -16.608152, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_zona`).
[^metadata]: Metadatos de catastro:manzanas_zona en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_zona/datapackage.json`).
