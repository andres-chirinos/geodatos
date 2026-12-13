---
type: "Dataset"
title: "Capitales Departamentales"
description: "Capa vectorial Poblaciones:Capitales Departamentales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/metadata.json"
    title: "Metadatos de Poblaciones:Capitales Departamentales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitales Departamentales"
    alt_label:
      - "Poblaciones:Capitales Departamentales"
      - "geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2045
      sha256: "8542a293702c343f5599a738e946b23ef407ee5ec4db2e263d9604eaede24941"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1833
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18289
      sha256: "96363b30482ff7b16622e8a18ff89d24c50302518aba10e545697fa8e846ea1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.776889, -21.530008, -63.179564, -11.033967]
---

# Capitales Departamentales

Capa vectorial Poblaciones:Capitales Departamentales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Poblaciones:Capitales Departamentales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales`](https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.776889, -21.530008, -63.179564, -11.033967]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_capitales_departamentales`).
[^metadata]: Metadatos de Poblaciones:Capitales Departamentales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_capitales_departamentales/datapackage.json`).
