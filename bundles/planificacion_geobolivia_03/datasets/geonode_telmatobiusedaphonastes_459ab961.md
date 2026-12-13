---
type: "Dataset"
title: "Telmatobiusedaphonastes"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/metadata.json"
    title: "Metadatos de geonode:telmatobiusedaphonastes_459ab961 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Telmatobiusedaphonastes"
    alt_label:
      - "geonode:telmatobiusedaphonastes_459ab961"
      - "geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3026
      sha256: "6d7e2cbf1ee335f8fb5d89760698863a02359da561740916ec56e2d3bfce8441"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3892
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19060
      sha256: "1aec97f055c52b9bf1af856e7eb084fba831ea2b4f0edd5bb206aca66da5035b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.758327, -17.833331, -64.666661, -17.741664]
---

# Telmatobiusedaphonastes

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:telmatobiusedaphonastes_459ab961`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-64.758327, -17.833331, -64.666661, -17.741664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telmatobiusedaphonastes_459ab961`).
[^metadata]: Metadatos de geonode:telmatobiusedaphonastes_459ab961 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telmatobiusedaphonastes_459ab961/datapackage.json`).
