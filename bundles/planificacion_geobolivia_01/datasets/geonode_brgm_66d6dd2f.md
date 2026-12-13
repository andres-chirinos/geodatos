---
type: "Dataset"
title: "Zonas de riesgo del BRGM en las ciudades de La Paz y El Alto (2011)"
description: "Zonas de riesgo del BRGM - Bureau de Recherche Geologique et Minerie (Oficina de Investigación Geológica y Minería) en las ciudades de La Paz y El Alto. donde se observa las zonas riesgo natural, zonas sin riesgo y zonas sin ningún arreglo, proporcionando la herramienta necesaria, para llevar a cab…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/metadata.json"
    title: "Metadatos de geonode:brgm_66d6dd2f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de riesgo del BRGM en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:brgm_66d6dd2f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 785596
      sha256: "ee2099d99a0ff5c0b482606dc46bbbcb5a898eda1c5d2e670ddbb2ced54bc90d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2167526
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 401859
      sha256: "fb50134b87fd520ad676b429e5334ac589d8fd65b536947cc30f4902b412cea1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.228247, -16.670882, -68.02474, -16.445395]
---

# Zonas de riesgo del BRGM en las ciudades de La Paz y El Alto (2011)

Zonas de riesgo del BRGM - Bureau de Recherche Geologique et Minerie (Oficina de Investigación Geológica y Minería) en las ciudades de La Paz y El Alto. donde se observa las zonas riesgo natural, zonas sin riesgo y zonas sin ningún arreglo, proporcionando la herramienta necesaria, para llevar a cabo las actividades de localizar, controlar, dar seguimiento y representar en forma gráfica, los agentes generadores de riesgos. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:brgm_66d6dd2f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.228247, -16.670882, -68.02474, -16.445395]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_brgm_66d6dd2f`).
[^metadata]: Metadatos de geonode:brgm_66d6dd2f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brgm_66d6dd2f/datapackage.json`).
