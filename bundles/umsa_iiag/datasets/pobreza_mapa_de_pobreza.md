---
type: "Dataset"
title: "pobreza"
description: "Capa vectorial Pobreza:Mapa de Pobreza de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/metadata.json"
    title: "Metadatos de Pobreza:Mapa de Pobreza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pobreza"
    alt_label:
      - "Pobreza:Mapa de Pobreza"
      - "geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8509916
      sha256: "66cd356e7a69206e51323681d4ef25ec04a76e99fe3689b940067bc688ed5bc0"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32748668
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6961566
      sha256: "b84c72b2167688eb4c4d5ac050691d9e256b271a07dbc3067f4c10ebfff1c657"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# pobreza

Capa vectorial Pobreza:Mapa de Pobreza de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Pobreza:Mapa de Pobreza`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza`](https://archive.org/details/geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza) (`https://archive.org/details/geodatosbolivia_umsa_iiag_pobreza_mapa_de_pobreza`).
[^metadata]: Metadatos de Pobreza:Mapa de Pobreza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/pobreza_mapa_de_pobreza/datapackage.json`).
