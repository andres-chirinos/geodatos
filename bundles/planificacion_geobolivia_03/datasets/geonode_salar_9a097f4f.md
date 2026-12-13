---
type: "Dataset"
title: "Salares en Bolivia (2002)"
description: "Ubicación geográfica de los salares en Bolivia donde podemos observar al salar de Uyuni, Coipasa, Chiguana y Empexa, que son lagos superficiales en cuyos sedimentos dominan las sales precipitadas por la fuerte evaporación, que a largo plazo siempre es mayor que la alimentación o entrada de las agua…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/metadata.json"
    title: "Metadatos de geonode:salar_9a097f4f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salares en Bolivia (2002)"
    alt_label:
      - "geonode:salar_9a097f4f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 47246
      sha256: "b4e8cf3a9f7b6e123f75ecde0e515d99661dcade514e15509355d402caa2f770"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101097
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36391
      sha256: "07c680cd4d82c8dc6f14ae6c04ae8a94361dc3d822b47b514e2b91e0331a5644"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.634146, -21.236136, -66.927635, -19.020296]
---

# Salares en Bolivia (2002)

Ubicación geográfica de los salares en Bolivia donde podemos observar al salar de Uyuni, Coipasa, Chiguana y Empexa, que son lagos superficiales en cuyos sedimentos dominan las sales precipitadas por la fuerte evaporación, que a largo plazo siempre es mayor que la alimentación o entrada de las aguas en la cuenca. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:salar_9a097f4f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.634146, -21.236136, -66.927635, -19.020296]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_salar_9a097f4f`).
[^metadata]: Metadatos de geonode:salar_9a097f4f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_salar_9a097f4f/datapackage.json`).
