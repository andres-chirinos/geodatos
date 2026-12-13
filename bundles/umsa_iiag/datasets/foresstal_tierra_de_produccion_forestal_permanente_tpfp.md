---
type: "Dataset"
title: "ForestalPermanente"
description: "Capa vectorial Foresstal:Tierra de Produccion Forestal Permanente - TPFP de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/metadata.json"
    title: "Metadatos de Foresstal:Tierra de Produccion Forestal Permanente - TPFP en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/datapackage.json"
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
      - "Foresstal:Tierra de Produccion Forestal Permanente - TPFP"
      - "geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1233811
      sha256: "52fe061154aa3cec728bdd14d46f563b02978f52fb08e40d710eeab25d8bc950"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2837666
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.503261, -22.706731, -57.425812, -9.65079]
---

# ForestalPermanente

Capa vectorial Foresstal:Tierra de Produccion Forestal Permanente - TPFP de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Foresstal:Tierra de Produccion Forestal Permanente - TPFP`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp`](https://archive.org/details/geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 154
- **Extensión WGS84:** `[-69.503261, -22.706731, -57.425812, -9.65079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp) (`https://archive.org/details/geodatosbolivia_umsa_iiag_foresstal_tierra_de_produccion_forestal_permanente_tpfp`).
[^metadata]: Metadatos de Foresstal:Tierra de Produccion Forestal Permanente - TPFP en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_tierra_de_produccion_forestal_permanente_tpfp/datapackage.json`).
