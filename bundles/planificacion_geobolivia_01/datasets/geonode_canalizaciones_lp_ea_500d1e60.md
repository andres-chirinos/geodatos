---
type: "Dataset"
title: "Canalización de ríos en las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución y localización de las canalizaciones de los ríos de las ciudades de La Paz y El Alto, y así poder realizar estudios hidrológicos, así como para el diseño de obras de ingeniería, a fin de elaborar los proyectos de adecuación y protección para los demás aflu…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/metadata.json"
    title: "Metadatos de geonode:canalizaciones_lp_ea_500d1e60 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Canalización de ríos en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:canalizaciones_lp_ea_500d1e60"
      - "geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 259904
      sha256: "01262960d0985adf1d3c449bddd978fffce1823317c70f8196b7dec13069fd75"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 598951
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85168
      sha256: "e0bcf1ddaa410c0d42d0f1fb7fef29bf571577c82eba8594d39a1e0f9ffcfe4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.265694, -16.560691, -68.035099, -16.450321]
---

# Canalización de ríos en las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución y localización de las canalizaciones de los ríos de las ciudades de La Paz y El Alto, y así poder realizar estudios hidrológicos, así como para el diseño de obras de ingeniería, a fin de elaborar los proyectos de adecuación y protección para los demás afluentes. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:canalizaciones_lp_ea_500d1e60`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 332
- **Extensión WGS84:** `[-68.265694, -16.560691, -68.035099, -16.450321]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_canalizaciones_lp_ea_500d1e60`).
[^metadata]: Metadatos de geonode:canalizaciones_lp_ea_500d1e60 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_canalizaciones_lp_ea_500d1e60/datapackage.json`).
