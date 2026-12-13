---
type: "Dataset"
title: "lenoxusapicalis"
description: "Capa vectorial geonode:lenoxusapicalis de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/metadata.json"
    title: "Metadatos de geonode:lenoxusapicalis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lenoxusapicalis"
    alt_label:
      - "geonode:lenoxusapicalis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 115605
      sha256: "fa7be409b0fd3e65a69516825a2e226314e6590d2b1de34cac65eb46439d0031"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2588772
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127430
      sha256: "5d192cbf78c829359d3f8b08a612dd4009264432c10af02dcaf31411ded12c36"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.941661, -18.066664, -63.799994, -11.366664]
---

# lenoxusapicalis

Capa vectorial geonode:lenoxusapicalis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:lenoxusapicalis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3752
- **Extensión WGS84:** `[-73.941661, -18.066664, -63.799994, -11.366664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lenoxusapicalis`).
[^metadata]: Metadatos de geonode:lenoxusapicalis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lenoxusapicalis/datapackage.json`).
