---
type: "Dataset"
title: "Transformadores eléctricos de las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de los postes de transformación de las líneas de alta tensión para el suministro de energía en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/metadata.json"
    title: "Metadatos de geonode:transformateurs_lpea_9dd705db en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transformadores eléctricos de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:transformateurs_lpea_9dd705db"
      - "geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5018
      sha256: "70c0ce46a178bc3bd16bd890a711dc93229776463340ad5963a9cfa697b52234"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10732
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19324
      sha256: "4ecbc70507feeb2d0338c4da600a7f1b9de27c1aef2e854f9bfa68c7454b2207"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039467, -17.967667, -67.0461, -15.804782]
---

# Transformadores eléctricos de las ciudades de La Paz y El Alto (2011)

Información geoespacial de los postes de transformación de las líneas de alta tensión para el suministro de energía en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:transformateurs_lpea_9dd705db`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.039467, -17.967667, -67.0461, -15.804782]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transformateurs_lpea_9dd705db`).
[^metadata]: Metadatos de geonode:transformateurs_lpea_9dd705db en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transformateurs_lpea_9dd705db/datapackage.json`).
