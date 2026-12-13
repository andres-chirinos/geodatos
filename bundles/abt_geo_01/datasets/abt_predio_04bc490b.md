---
type: "Dataset"
title: "predio_04bc490b"
description: "Capa vectorial abt:predio_04bc490b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_04bc490b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_04bc490b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/metadata.json"
    title: "Metadatos de abt:predio_04bc490b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_04bc490b"
    alt_label:
      - "abt:predio_04bc490b"
      - "geodatosbolivia_abt_geo_abt_predio_04bc490b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_04bc490b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7444
      sha256: "f4c7a1978a5bd61f4a1b094dd128897509bc90bb00edf3e280825bc7e427e7b5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_04bc490b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1413
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_04bc490b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16984
      sha256: "1fe5e3876a4cebb4f94bf4c736abe1c2482f80677487d84ae9c1fb56c63864d5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.636098, -17.633918, -63.616118, -17.617588]
---

# predio_04bc490b

Capa vectorial abt:predio_04bc490b de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_04bc490b`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_04bc490b`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_04bc490b)[^archive]
- **Fecha de archivado:** `2026-09-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.636098, -17.633918, -63.616118, -17.617588]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_04bc490b) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_04bc490b`).
[^metadata]: Metadatos de abt:predio_04bc490b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_04bc490b/datapackage.json`).
