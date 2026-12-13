---
type: "Dataset"
title: "Actores institucionales en las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución espacial de los establecimientos principales en casos de emergencia, entidades como Gobiernos municipales, fuerzas armadas, bomberos policias, etc. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urban…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/metadata.json"
    title: "Metadatos de geonode:actores_a6c7287d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actores institucionales en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:actores_a6c7287d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10459
      sha256: "f5dc228dd9dfd10726a30d171726d459e245a58da82bd576a0e1ab3c8c26fc9f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35783
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23656
      sha256: "863f156438dd2f0c4f9ea384f30bf2c2041edc2aea5861be51e23153f2aaff5f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199841, -16.543125, -68.057825, -16.472127]
---

# Actores institucionales en las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución espacial de los establecimientos principales en casos de emergencia, entidades como Gobiernos municipales, fuerzas armadas, bomberos policias, etc. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:actores_a6c7287d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-68.199841, -16.543125, -68.057825, -16.472127]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_actores_a6c7287d`).
[^metadata]: Metadatos de geonode:actores_a6c7287d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actores_a6c7287d/datapackage.json`).
