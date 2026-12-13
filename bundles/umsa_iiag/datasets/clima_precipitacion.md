---
type: "Dataset"
title: "pcpn_anual"
description: "Capa vectorial clima:Precipitacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_clima_precipitacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_precipitacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/metadata.json"
    title: "Metadatos de clima:Precipitacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pcpn_anual"
    alt_label:
      - "clima:Precipitacion"
      - "geodatosbolivia_umsa_iiag_clima_precipitacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_precipitacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 418026
      sha256: "beb630ed0db6d7529fdd44ccf5c56076a98be098a09d7f4264b137011bf46009"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_precipitacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 801235
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_precipitacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 131297
      sha256: "a852f19d61b3f81bc67195b10a9ab5d571581a4b3163899c414c1c03ecea179b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.895281, -22.92977, -57.409121, -9.642298]
---

# pcpn_anual

Capa vectorial clima:Precipitacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `clima:Precipitacion`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_clima_precipitacion`](https://archive.org/details/geodatosbolivia_umsa_iiag_clima_precipitacion)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-69.895281, -22.92977, -57.409121, -9.642298]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_precipitacion) (`https://archive.org/details/geodatosbolivia_umsa_iiag_clima_precipitacion`).
[^metadata]: Metadatos de clima:Precipitacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_precipitacion/datapackage.json`).
