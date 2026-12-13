---
type: "Dataset"
title: "Contenedores de basura en las ciudades de La Paz y El Alto (2011)"
description: "Ubicación geográfica e información de contenedores de residuos sólidos en las ciudades de La Paz y El Alto, la buena ubicación de estos objetos no se debe convertir en una constante molestia para los vecinos si no debe encontrarse en lugares estratégicos. Elaborado por el Programa Andino de formaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/metadata.json"
    title: "Metadatos de geonode:contenedores_lpea_0759ed91 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contenedores de basura en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:contenedores_lpea_0759ed91"
      - "geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13368
      sha256: "206aeea2ca370f487761932fe236f7f0c17f2e4266e87251976a14cf85187bd3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65333
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27876
      sha256: "d17a3a3c0beaa504ffe1d7695e88ab7247523e171c4d0404d957e15d780ee691"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.225346, -16.583173, -68.060624, -16.450129]
---

# Contenedores de basura en las ciudades de La Paz y El Alto (2011)

Ubicación geográfica e información de contenedores de residuos sólidos en las ciudades de La Paz y El Alto, la buena ubicación de estos objetos no se debe convertir en una constante molestia para los vecinos si no debe encontrarse en lugares estratégicos. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:contenedores_lpea_0759ed91`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 174
- **Extensión WGS84:** `[-68.225346, -16.583173, -68.060624, -16.450129]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_lpea_0759ed91`).
[^metadata]: Metadatos de geonode:contenedores_lpea_0759ed91 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_lpea_0759ed91/datapackage.json`).
