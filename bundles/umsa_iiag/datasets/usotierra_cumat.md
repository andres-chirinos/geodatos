---
type: "Dataset"
title: "CUMAT_2001"
description: "Capa vectorial UsoTierra:CUMAT de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_cumat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_usotierra_cumat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/metadata.json"
    title: "Metadatos de UsoTierra:CUMAT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CUMAT_2001"
    alt_label:
      - "UsoTierra:CUMAT"
      - "geodatosbolivia_umsa_iiag_usotierra_cumat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_cumat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3265296
      sha256: "35e863f2487a322843029fbab4655eac7f613c4b112e1480f9ffe41ed9ea4299"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_cumat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10877581
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_cumat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1188156
      sha256: "0a28508b5c6f36a04edfb1ebbfa8bf1f497a6398483735f51fa5a0a85b185f5e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.051158, -22.917177, -57.457901, -9.657808]
---

# CUMAT_2001

Capa vectorial UsoTierra:CUMAT de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `UsoTierra:CUMAT`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_usotierra_cumat`](https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_cumat)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 180
- **Extensión WGS84:** `[-70.051158, -22.917177, -57.457901, -9.657808]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_usotierra_cumat) (`https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_cumat`).
[^metadata]: Metadatos de UsoTierra:CUMAT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_cumat/datapackage.json`).
