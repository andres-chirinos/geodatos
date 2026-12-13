---
type: "Dataset"
title: "Distrito cobija"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/metadata.json"
    title: "Metadatos de geonode:distrito_cobija_3462c0a4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distrito cobija"
    alt_label:
      - "geonode:distrito_cobija_3462c0a4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9902
      sha256: "d451521fbd9554f01724bb1c914506d4ce7fde265a3ab4794343e8c26a6ccdac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21025
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26790
      sha256: "1fbc93a4c042999a0125ab4ea977ff619cc0deae012ebe94f14961385264ba13"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.808172, -11.148721, -68.747922, -10.997087]
---

# Distrito cobija

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:distrito_cobija_3462c0a4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.808172, -11.148721, -68.747922, -10.997087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_cobija_3462c0a4`).
[^metadata]: Metadatos de geonode:distrito_cobija_3462c0a4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_cobija_3462c0a4/datapackage.json`).
