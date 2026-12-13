---
type: "Dataset"
title: "Isotermas"
description: "Capa vectorial clima:Isotermas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_clima_isotermas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_isotermas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/metadata.json"
    title: "Metadatos de clima:Isotermas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isotermas"
    alt_label:
      - "clima:Isotermas"
      - "geodatosbolivia_umsa_iiag_clima_isotermas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_isotermas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62090
      sha256: "e743ad3eb8dec21a557ec60be2e9006c7922b0cb332918be6937767bd5caa0fc"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_isotermas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116992
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_isotermas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53628
      sha256: "b388441ebd0366ab67e481fc7fd5573d37996b992fc3b97b02f0f274b473001c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.591809, -22.88667, -57.869075, -10.324897]
---

# Isotermas

Capa vectorial clima:Isotermas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `clima:Isotermas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_clima_isotermas`](https://archive.org/details/geodatosbolivia_umsa_iiag_clima_isotermas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.591809, -22.88667, -57.869075, -10.324897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_isotermas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_clima_isotermas`).
[^metadata]: Metadatos de clima:Isotermas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_isotermas/datapackage.json`).
