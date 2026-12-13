---
type: "Dataset"
title: "Area_Protegida_Municipal"
description: "Capa vectorial bolivia:Area_Protegida_Municipal de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/metadata.json"
    title: "Metadatos de bolivia:Area_Protegida_Municipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area_Protegida_Municipal"
    alt_label:
      - "bolivia:Area_Protegida_Municipal"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 271171
      sha256: "862b7a236dc83fb8ec50e4ed6a14e33136c7bc43e40461f454154972f3848dd2"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 541519
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49895
      sha256: "f96c933266faf9ee537c47b5135b8f9b7864a077cdfcf9d5e0248bfbb58cec92"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.813627, -21.898384, -59.740255, -10.964265]
---

# Area_Protegida_Municipal

Capa vectorial bolivia:Area_Protegida_Municipal de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Area_Protegida_Municipal`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-68.813627, -21.898384, -59.740255, -10.964265]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_area_protegida_municipal`).
[^metadata]: Metadatos de bolivia:Area_Protegida_Municipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_area_protegida_municipal/datapackage.json`).
