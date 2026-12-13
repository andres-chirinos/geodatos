---
type: "Dataset"
title: "sit_lpm_casasdecambio"
description: "Capa vectorial sit:sit_lpm_casasdecambio de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/metadata.json"
    title: "Metadatos de sit:sit_lpm_casasdecambio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_lpm_casasdecambio"
    alt_label:
      - "sit:sit_lpm_casasdecambio"
      - "geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5811
      sha256: "f065bad6da7bd7b76be9fe7919b16127ee70e6ac09593c53edf0159a1a80b894"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9408
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18943
      sha256: "999ab13f4f33e815e6a028be77cb32fcb96b3b0abdb354f4c9d097235f70e306"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140967, -16.509127, -68.124834, -16.488675]
---

# sit_lpm_casasdecambio

Capa vectorial sit:sit_lpm_casasdecambio de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_lpm_casasdecambio`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.140967, -16.509127, -68.124834, -16.488675]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_casasdecambio`).
[^metadata]: Metadatos de sit:sit_lpm_casasdecambio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_casasdecambio/datapackage.json`).
