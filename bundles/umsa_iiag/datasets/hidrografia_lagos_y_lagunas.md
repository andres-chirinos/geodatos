---
type: "Dataset"
title: "lagos_lagunas"
description: "Capa vectorial Hidrografia:Lagos y Lagunas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/metadata.json"
    title: "Metadatos de Hidrografia:Lagos y Lagunas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lagos_lagunas"
    alt_label:
      - "Hidrografia:Lagos y Lagunas"
      - "geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1031906
      sha256: "56721869a11f7d540f3b9d2fb7476e7bdf28cfbb659940aa88fb3311a4a0b43d"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2345151
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 228223
      sha256: "e25617a067a99dc54f11767a91651d65e7476cb441c20daae7fb061bf57c670b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034383, -22.873866, -57.519195, -10.845479]
---

# lagos_lagunas

Capa vectorial Hidrografia:Lagos y Lagunas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Hidrografia:Lagos y Lagunas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas`](https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1439
- **Extensión WGS84:** `[-70.034383, -22.873866, -57.519195, -10.845479]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_lagos_y_lagunas`).
[^metadata]: Metadatos de Hidrografia:Lagos y Lagunas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_lagos_y_lagunas/datapackage.json`).
