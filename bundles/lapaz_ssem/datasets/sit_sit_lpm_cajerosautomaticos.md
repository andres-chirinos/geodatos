---
type: "Dataset"
title: "sit_lpm_cajerosautomaticos"
description: "Capa vectorial sit:sit_lpm_cajerosautomaticos de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/metadata.json"
    title: "Metadatos de sit:sit_lpm_cajerosautomaticos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_lpm_cajerosautomaticos"
    alt_label:
      - "sit:sit_lpm_cajerosautomaticos"
      - "geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6704
      sha256: "0785b75994a493da9865e6d1c46853c4a2e817b1d269fe549e61d39e47709a6c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19291
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20363
      sha256: "b1ecaa6ed83d5a25fd698ce0b9131b24edd0ad31c83b67045bb8eddc6a967154"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.143176, -16.540737, -68.072649, -16.479504]
---

# sit_lpm_cajerosautomaticos

Capa vectorial sit:sit_lpm_cajerosautomaticos de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_lpm_cajerosautomaticos`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.143176, -16.540737, -68.072649, -16.479504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_cajerosautomaticos`).
[^metadata]: Metadatos de sit:sit_lpm_cajerosautomaticos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_cajerosautomaticos/datapackage.json`).
