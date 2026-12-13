---
type: "Dataset"
title: "evapotranspiracion_potencial_c"
description: "Capa vectorial bolivia:evapotranspiracion_potencial_c de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/metadata.json"
    title: "Metadatos de bolivia:evapotranspiracion_potencial_c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "evapotranspiracion_potencial_c"
    alt_label:
      - "bolivia:evapotranspiracion_potencial_c"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1220716
      sha256: "527be4308da9f736b9d5b111b17ef0a29a069ae861a4bd2e24a3de491127f353"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3479841
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 322989
      sha256: "63ce90505492853512e7b6bd55428609792f0ec3c1ee4a5923cfe4c474d00a02"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.035251, -22.88048, -57.691599, -9.669758]
---

# evapotranspiracion_potencial_c

Capa vectorial bolivia:evapotranspiracion_potencial_c de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:evapotranspiracion_potencial_c`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-70.035251, -22.88048, -57.691599, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_evapotranspiracion_potencial_c`).
[^metadata]: Metadatos de bolivia:evapotranspiracion_potencial_c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_evapotranspiracion_potencial_c/datapackage.json`).
