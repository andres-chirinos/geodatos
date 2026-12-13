---
type: "Dataset"
title: "PlataformasSitram"
description: "Plataformas del SITRAM"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plataformassitram"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plataformassitram)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/metadata.json"
    title: "Metadatos de sit:plataformassitram en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PlataformasSitram"
    alt_label:
      - "sit:plataformassitram"
      - "geodatosbolivia_lapaz_sit_alt_sit_plataformassitram"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plataformassitram/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10621
      sha256: "696a1768aad5645c2633368179c6f5245fb23c489aca0758f00ba2ef02faf34f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plataformassitram/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33234
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plataformassitram/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19331
      sha256: "eb014158d1f46411db7a4038b498dfce5d1839385c8c8bc68f056400cfc60547"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15306, -16.539839, -68.085758, -16.490702]
---

# PlataformasSitram

Plataformas del SITRAM

## Ficha técnica

- **Capa original:** `sit:plataformassitram`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_plataformassitram`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plataformassitram)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-68.15306, -16.539839, -68.085758, -16.490702]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plataformassitram) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plataformassitram`).
[^metadata]: Metadatos de sit:plataformassitram en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plataformassitram/datapackage.json`).
