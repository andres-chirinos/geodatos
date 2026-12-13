---
type: "Dataset"
title: "Revisar PDC Cuenca Alta del río La Paz - Geología Estructural (Revisar)"
description: "El conjunto de datos Muestra las estructuras geológicas en la Cuenca Alta del Río de la Paz: fallas, anticlinales y sinclinales. Descripción por campo: • gml_id: Tipo de estructura Geológica • Estructra: Estructura Geológica"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/metadata.json"
    title: "Metadatos de geonode:geologia_estructural_89626669 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Revisar PDC Cuenca Alta del río La Paz - Geología Estructural (Revisar)"
    alt_label:
      - "geonode:geologia_estructural_89626669"
      - "geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9803
      sha256: "b56d16b95ed72d61b9fb3970082ae1cfdc5cf2625cae58007afdaadd478f3c8b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19449
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36332
      sha256: "71cfe1a056e62f3da94104de9092ff7c50ce86350003398e5eeba92b716b1668"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144979, -16.8325, -67.695667, -16.319238]
---

# Revisar PDC Cuenca Alta del río La Paz - Geología Estructural (Revisar)

El conjunto de datos Muestra las estructuras geológicas en la Cuenca Alta del Río de la Paz: fallas, anticlinales y sinclinales. Descripción por campo: • gml_id: Tipo de estructura Geológica • Estructra: Estructura Geológica

## Ficha técnica

- **Capa original:** `geonode:geologia_estructural_89626669`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.144979, -16.8325, -67.695667, -16.319238]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geologia_estructural_89626669`).
[^metadata]: Metadatos de geonode:geologia_estructural_89626669 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geologia_estructural_89626669/datapackage.json`).
