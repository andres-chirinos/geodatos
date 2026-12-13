---
type: "Dataset"
title: "CasosDepLaPaz"
description: "Capa vectorial sit:CasosDepLaPaz de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/metadata.json"
    title: "Metadatos de sit:CasosDepLaPaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CasosDepLaPaz"
    alt_label:
      - "sit:CasosDepLaPaz"
      - "geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7718613
      sha256: "ed0a962c125f5ee55b3d53e58d397218b6be982359c2d929026fdf7239232cde"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123368206
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 503457
      sha256: "d28df894c5422460a3f99597e2281c1aa5414e10bda3dfabf3a5cb4426395cbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.512043, -17.865701, -66.868404, -13.757801]
---

# CasosDepLaPaz

Capa vectorial sit:CasosDepLaPaz de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:CasosDepLaPaz`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-69.512043, -17.865701, -66.868404, -13.757801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_casosdeplapaz`).
[^metadata]: Metadatos de sit:CasosDepLaPaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casosdeplapaz/datapackage.json`).
