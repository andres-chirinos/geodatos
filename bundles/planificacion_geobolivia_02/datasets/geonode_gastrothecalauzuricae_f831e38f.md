---
type: "Dataset"
title: "Gastrothecalauzuricae"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/metadata.json"
    title: "Metadatos de geonode:gastrothecalauzuricae_f831e38f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gastrothecalauzuricae"
    alt_label:
      - "geonode:gastrothecalauzuricae_f831e38f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3090
      sha256: "e1ac86e6a74593f21f6eeec749d558c4193f005f70645bda200879003c5b3258"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4460
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19122
      sha256: "9010097c72f80ce2b421e8dd2183ee1781edd03df4ea8bb040a60e3733792e5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.799994, -17.808331, -64.708327, -17.716664]
---

# Gastrothecalauzuricae

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:gastrothecalauzuricae_f831e38f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-64.799994, -17.808331, -64.708327, -17.716664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gastrothecalauzuricae_f831e38f`).
[^metadata]: Metadatos de geonode:gastrothecalauzuricae_f831e38f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gastrothecalauzuricae_f831e38f/datapackage.json`).
