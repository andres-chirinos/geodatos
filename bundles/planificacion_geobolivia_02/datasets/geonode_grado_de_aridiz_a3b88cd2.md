---
type: "Dataset"
title: "Grado de aridiz"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/metadata.json"
    title: "Metadatos de geonode:grado_de_aridiz_a3b88cd2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grado de aridiz"
    alt_label:
      - "geonode:grado_de_aridiz_a3b88cd2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 418720
      sha256: "b7e619903f5251493a71eee8a822feee6ce0f3c95fd434e1db62a06760dfee17"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1046145
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135337
      sha256: "53a5584fd8966409a99dc649c1ef872925e4f76b0015699ccb946336cb022c0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.917969, -57.428363, -9.656503]
---

# Grado de aridiz

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:grado_de_aridiz_a3b88cd2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.651537, -22.917969, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_grado_de_aridiz_a3b88cd2`).
[^metadata]: Metadatos de geonode:grado_de_aridiz_a3b88cd2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_grado_de_aridiz_a3b88cd2/datapackage.json`).
