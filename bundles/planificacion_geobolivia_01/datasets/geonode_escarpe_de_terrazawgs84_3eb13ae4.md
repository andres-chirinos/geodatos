---
type: "Dataset"
title: "Escarpe de terraza"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/metadata.json"
    title: "Metadatos de geonode:escarpe_de_terrazawgs84_3eb13ae4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Escarpe de terraza"
    alt_label:
      - "geonode:escarpe_de_terrazawgs84_3eb13ae4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101009
      sha256: "64431db2277adcce737f1e7bd9ec65329a450a58ec1c535717ac61f378e16cc7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 303669
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43007
      sha256: "ac680196662f19ae448f9bca1960096694d352a9c7e0cc2e8242eb4ec1e27954"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.159154, -16.477999, -68.08552, -16.431876]
---

# Escarpe de terraza

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:escarpe_de_terrazawgs84_3eb13ae4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 127
- **Extensión WGS84:** `[-68.159154, -16.477999, -68.08552, -16.431876]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_terrazawgs84_3eb13ae4`).
[^metadata]: Metadatos de geonode:escarpe_de_terrazawgs84_3eb13ae4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_terrazawgs84_3eb13ae4/datapackage.json`).
