---
type: "Dataset"
title: "estaciones_activas"
description: "Capa vectorial geodesia:estaciones_activas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_geodesia_estaciones_activas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_geodesia_estaciones_activas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/metadata.json"
    title: "Metadatos de geodesia:estaciones_activas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "estaciones_activas"
    alt_label:
      - "geodesia:estaciones_activas"
      - "geodatosbolivia_umsa_iiag_geodesia_estaciones_activas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_geodesia_estaciones_activas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10774
      sha256: "b9757bef12026c2360de909d6376d297d28c7028bef04a081d66fe54d47111e3"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_geodesia_estaciones_activas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25036
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_geodesia_estaciones_activas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24704
      sha256: "f982169697ccd8e8353066a21a4fa9d5e9ea5e705961d27954608e871e689ef1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4446, -22.0171, -57.79916, -10.99965]
---

# estaciones_activas

Capa vectorial geodesia:estaciones_activas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geodesia:estaciones_activas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_geodesia_estaciones_activas`](https://archive.org/details/geodatosbolivia_umsa_iiag_geodesia_estaciones_activas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-69.4446, -22.0171, -57.79916, -10.99965]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_geodesia_estaciones_activas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_geodesia_estaciones_activas`).
[^metadata]: Metadatos de geodesia:estaciones_activas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/geodesia_estaciones_activas/datapackage.json`).
