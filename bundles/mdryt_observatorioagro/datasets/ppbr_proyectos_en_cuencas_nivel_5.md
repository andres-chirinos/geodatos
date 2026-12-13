---
type: "Dataset"
title: "PROYECTOS_EN_CUENCAS_NIVEL_5"
description: "Capa vectorial ppbr:PROYECTOS_EN_CUENCAS_NIVEL_5 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/metadata.json"
    title: "Metadatos de ppbr:PROYECTOS_EN_CUENCAS_NIVEL_5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PROYECTOS_EN_CUENCAS_NIVEL_5"
    alt_label:
      - "ppbr:PROYECTOS_EN_CUENCAS_NIVEL_5"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17309824
      sha256: "ff5e35272e874dd95004fa8681e35c1626d884b8a7d0eba4b17c82ca41e938ac"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48705620
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1770517
      sha256: "a317adab6bf9a996b8cc9246d761c514da1665c58bbd9359f730973f784152be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574983, -22.788832, -61.13518, -12.499291]
---

# PROYECTOS_EN_CUENCAS_NIVEL_5

Capa vectorial ppbr:PROYECTOS_EN_CUENCAS_NIVEL_5 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PROYECTOS_EN_CUENCAS_NIVEL_5`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 264
- **Extensión WGS84:** `[-69.574983, -22.788832, -61.13518, -12.499291]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_proyectos_en_cuencas_nivel_5`).
[^metadata]: Metadatos de ppbr:PROYECTOS_EN_CUENCAS_NIVEL_5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proyectos_en_cuencas_nivel_5/datapackage.json`).
