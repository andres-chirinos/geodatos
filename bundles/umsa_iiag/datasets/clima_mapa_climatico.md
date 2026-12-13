---
type: "Dataset"
title: "clima"
description: "Capa vectorial clima:Mapa Climatico de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_clima_mapa_climatico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_mapa_climatico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/metadata.json"
    title: "Metadatos de clima:Mapa Climatico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "clima"
    alt_label:
      - "clima:Mapa Climatico"
      - "geodatosbolivia_umsa_iiag_clima_mapa_climatico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_mapa_climatico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 425209
      sha256: "d0969dab3f25ae6f16f1d0984a8bf5afa1f5e6526f9f59f181b20b38f0e0c452"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_mapa_climatico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1054368
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_clima_mapa_climatico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121741
      sha256: "b4525f928d988bfbf0fb5f6eee2bb4231e229ac6aa40fd0b54012c3b9ad30e67"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.91797, -57.428363, -9.656503]
---

# clima

Capa vectorial clima:Mapa Climatico de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `clima:Mapa Climatico`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_clima_mapa_climatico`](https://archive.org/details/geodatosbolivia_umsa_iiag_clima_mapa_climatico)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-69.651537, -22.91797, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_clima_mapa_climatico) (`https://archive.org/details/geodatosbolivia_umsa_iiag_clima_mapa_climatico`).
[^metadata]: Metadatos de clima:Mapa Climatico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/clima_mapa_climatico/datapackage.json`).
