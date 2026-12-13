---
type: "Dataset"
title: "Entrada Folklórica de Urkupiña - Ciudad Quillacollo, Cochabamba Bolivia (2019)"
description: "Información geoespacial del recorrido de la entrada folklórica de la Festividad de la Virgen de Urkupiña, organizado por la Asociación de Fraternidades Folklóricas Virgen de Urkupiña, a desarrollarse en la ciudad de Quillacollo departamento de Cochabamba el 14 de agosto del presente, con la partici…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/metadata.json"
    title: "Metadatos de geonode:ruta_folklorica_urkupina_cba2019_a6bf4283 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Entrada Folklórica de Urkupiña - Ciudad Quillacollo, Cochabamba Bolivia (2019)"
    alt_label:
      - "geonode:ruta_folklorica_urkupina_cba2019_a6bf4283"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4735
      sha256: "e2e989fd8c8ad1e1254ce2d4a9ea3a28987c8e48caebe28231c614b15409a456"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2036
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17189
      sha256: "b61e99678e056ce1dcbe2b1cd8c9228c8a23f2342ee6c6fc16c6aa41319e2eed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.282784, -17.413138, -66.276102, -17.390449]
---

# Entrada Folklórica de Urkupiña - Ciudad Quillacollo, Cochabamba Bolivia (2019)

Información geoespacial del recorrido de la entrada folklórica de la Festividad de la Virgen de Urkupiña, organizado por la Asociación de Fraternidades Folklóricas Virgen de Urkupiña, a desarrollarse en la ciudad de Quillacollo departamento de Cochabamba el 14 de agosto del presente, con la participación de más de 40 mil bailarines de 79 fraternidades que recorrerá más de 4.5 km, congregará visitantes nacionales e internacionales. La fiesta integrara danzas bolivianas como: Morenada, Caporal, Tinku, Salay, Pukllay, Diablada, Llamerada entre muchas otras. La ruta contempla la avenida Martín Cárdenas, 6 de Agosto, Ayacucho, Soruco, Blanco Galindo, Suárez Miranda, 20 de Diciembre, Waldo Ballivián, Plaza Bolívar, Héroes del Chaco, hasta llegar al frontis del templo. La tercera fiesta folklórica a nivel nacional luego del Carnaval de Oruro y del Gran Poder en La Paz. Información obtenida Gobierno Autónomo Municipal de Quillacollo a 12 agosto 2019.

## Ficha técnica

- **Capa original:** `geonode:ruta_folklorica_urkupina_cba2019_a6bf4283`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.282784, -17.413138, -66.276102, -17.390449]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruta_folklorica_urkupina_cba2019_a6bf4283`).
[^metadata]: Metadatos de geonode:ruta_folklorica_urkupina_cba2019_a6bf4283 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_folklorica_urkupina_cba2019_a6bf4283/datapackage.json`).
