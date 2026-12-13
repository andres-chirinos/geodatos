---
type: "Dataset"
title: "Centrales electricas de las ciudades de La Paz y El Alto (2010)"
description: "Información geoespacial de la distribución espacial de la generación de energía eléctrica en las ciudades de La Paz y El Alto, plantas de producción de electricidad en el área norte de La Paz como COBEE, HB, Zongo, y Taquesi. Elaborado por el Programa Andino de Formación y de Investigación sobre la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/metadata.json"
    title: "Metadatos de geonode:centrales_844eba8e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales electricas de las ciudades de La Paz y El Alto (2010)"
    alt_label:
      - "geonode:centrales_844eba8e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5200
      sha256: "2f5eac77399aeca13eb86bde11d999b7f99931d8a6e3994b7829515b7da9360b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6158
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22045
      sha256: "016e96af5c4b53378d257011ced31cc170d26fec127740fae21434da8d66826c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.179924, -16.562396, -67.738192, -16.041576]
---

# Centrales electricas de las ciudades de La Paz y El Alto (2010)

Información geoespacial de la distribución espacial de la generación de energía eléctrica en las ciudades de La Paz y El Alto, plantas de producción de electricidad en el área norte de La Paz como COBEE, HB, Zongo, y Taquesi. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:centrales_844eba8e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.179924, -16.562396, -67.738192, -16.041576]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centrales_844eba8e`).
[^metadata]: Metadatos de geonode:centrales_844eba8e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centrales_844eba8e/datapackage.json`).
