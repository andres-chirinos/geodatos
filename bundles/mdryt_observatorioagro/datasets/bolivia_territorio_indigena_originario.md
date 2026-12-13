---
type: "Dataset"
title: "Territorio_Indigena_Originario"
description: "Capa vectorial bolivia:Territorio_Indigena_Originario de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/metadata.json"
    title: "Metadatos de bolivia:Territorio_Indigena_Originario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Territorio_Indigena_Originario"
    alt_label:
      - "bolivia:Territorio_Indigena_Originario"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3454585
      sha256: "88220c6592309f11855558f7f7b8d5dc3f8567860b07d9c28c0d17bcb62de828"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9696465
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 959005
      sha256: "f02f2f1619922500c0ac6756d9a3a191b22d81046e7aba9965b06b140d748000"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.488925, -22.904059, -57.721526, -10.906417]
---

# Territorio_Indigena_Originario

Capa vectorial bolivia:Territorio_Indigena_Originario de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Territorio_Indigena_Originario`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1391
- **Extensión WGS84:** `[-69.488925, -22.904059, -57.721526, -10.906417]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_territorio_indigena_originario`).
[^metadata]: Metadatos de bolivia:Territorio_Indigena_Originario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_territorio_indigena_originario/datapackage.json`).
