---
type: "Dataset"
title: "BHS_evapotranspiracion_real_c"
description: "Capa vectorial bolivia:BHS_evapotranspiracion_real_c de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/metadata.json"
    title: "Metadatos de bolivia:BHS_evapotranspiracion_real_c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BHS_evapotranspiracion_real_c"
    alt_label:
      - "bolivia:BHS_evapotranspiracion_real_c"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2081424
      sha256: "51451b9df6abe7b71ea129bf4d3f8289faa957ae71799d629d8599bb7b009ace"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5290885
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 354450
      sha256: "36ba25f9beb3599323b345d63c031d471e6f49cfff8cc616072bbe3b99375675"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.880182, -57.691165, -9.669633]
---

# BHS_evapotranspiracion_real_c

Capa vectorial bolivia:BHS_evapotranspiracion_real_c de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:BHS_evapotranspiracion_real_c`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-69.644827, -22.880182, -57.691165, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_bhs_evapotranspiracion_real_c`).
[^metadata]: Metadatos de bolivia:BHS_evapotranspiracion_real_c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_bhs_evapotranspiracion_real_c/datapackage.json`).
