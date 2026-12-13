---
type: "Dataset"
title: "plan_de_uso_suelo"
description: "Capa vectorial bolivia:plan_de_uso_suelo de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/metadata.json"
    title: "Metadatos de bolivia:plan_de_uso_suelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "plan_de_uso_suelo"
    alt_label:
      - "bolivia:plan_de_uso_suelo"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14644868
      sha256: "f9d65895c2f79c0b5ef79cdbc1d415ad8cef380a68c1ce2b04a7d727e489fbc9"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66045555
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6569019
      sha256: "d8ef67862ac8f61e85bd3e29eebfd7573d3b74589980659aecf9d141906c25bc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644132, -22.906568, -57.45612, -9.677041]
---

# plan_de_uso_suelo

Capa vectorial bolivia:plan_de_uso_suelo de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:plan_de_uso_suelo`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8334
- **Extensión WGS84:** `[-69.644132, -22.906568, -57.45612, -9.677041]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_plan_de_uso_suelo`).
[^metadata]: Metadatos de bolivia:plan_de_uso_suelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_plan_de_uso_suelo/datapackage.json`).
