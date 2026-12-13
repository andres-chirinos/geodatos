---
type: "Dataset"
title: "ForestalPermanente"
description: "Capa vectorial vegetacion:Tierras de Produccion Forestal Permanente de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/metadata.json"
    title: "Metadatos de vegetacion:Tierras de Produccion Forestal Permanente en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ForestalPermanente"
    alt_label:
      - "vegetacion:Tierras de Produccion Forestal Permanente"
      - "geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1233795
      sha256: "5fe3dcaa5f5adf8485b18f9eb95dcc7056787ba69721f71669c3ecca6e845e42"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2836742
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 293648
      sha256: "dc0be25b50cb19585ad259164e16af44866bba054f8882c1bf6b2fe90c4d5326"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.503261, -22.706731, -57.425812, -9.65079]
---

# ForestalPermanente

Capa vectorial vegetacion:Tierras de Produccion Forestal Permanente de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `vegetacion:Tierras de Produccion Forestal Permanente`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente`](https://archive.org/details/geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 154
- **Extensión WGS84:** `[-69.503261, -22.706731, -57.425812, -9.65079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente) (`https://archive.org/details/geodatosbolivia_umsa_iiag_vegetacion_tierras_de_produccion_forestal_permanente`).
[^metadata]: Metadatos de vegetacion:Tierras de Produccion Forestal Permanente en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_tierras_de_produccion_forestal_permanente/datapackage.json`).
