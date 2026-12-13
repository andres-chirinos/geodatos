---
type: "Dataset"
title: "Area_Protegida_Nacional"
description: "Capa vectorial bolivia:Area_Protegida_Nacional de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/metadata.json"
    title: "Metadatos de bolivia:Area_Protegida_Nacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area_Protegida_Nacional"
    alt_label:
      - "bolivia:Area_Protegida_Nacional"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 396209
      sha256: "fe2164d8574dff5d8c1e444f11defdd84ea4c8c91af1d262f4be7b2821fcc56f"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 775738
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72998
      sha256: "b909dcd7b31a87865b978d972a9ec75bfd066b7ae7bc2ed873a12e448b901c8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.455205, -11.278329]
---

# Area_Protegida_Nacional

Capa vectorial bolivia:Area_Protegida_Nacional de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Area_Protegida_Nacional`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.455205, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_nacional`).
[^metadata]: Metadatos de bolivia:Area_Protegida_Nacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_nacional/datapackage.json`).
