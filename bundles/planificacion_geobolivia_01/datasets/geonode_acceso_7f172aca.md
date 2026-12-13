---
type: "Dataset"
title: "Accesibilidad de la cuenca del altiplano del departamento de La Paz (1998)"
description: "La accesibilidad transitabilidad desplazamiento es el grado en el que todas las personas pueden visitar un lugar o acceder a un servicio ya que la movilidad de poder desplazarnos de un lugar a otro es esencial para toda persona y en ese sentido, este mapa temático muestra las características de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/metadata.json"
    title: "Metadatos de geonode:acceso_7f172aca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Accesibilidad de la cuenca del altiplano del departamento de La Paz (1998)"
    alt_label:
      - "geonode:acceso_7f172aca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 167312
      sha256: "7ba89d5e0556aca03032f17f21dccd3694e922d1aba40dec668639ca212f0bb4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 501944
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135624
      sha256: "d6b40551620e44216cbf5f3d39093a1a9b6467068a5a2c1008d0624515f26c44"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643947, -18.059989, -67.461333, -14.655476]
---

# Accesibilidad de la cuenca del altiplano del departamento de La Paz (1998)

La accesibilidad transitabilidad desplazamiento es el grado en el que todas las personas pueden visitar un lugar o acceder a un servicio ya que la movilidad de poder desplazarnos de un lugar a otro es esencial para toda persona y en ese sentido, este mapa temático muestra las características de la accesibilidad geográfica a través de sus medios de transporte ( carreteras ferroviarias lacustre aéreo etc ), además de la cobertura de telecomunicaciones. Este análisis de movilidad fue realizado en función a cuatro categorías por el tiempo de acceso a distintas áreas del altiplano del departamento de La Paz. Elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y la Red de Sistema de Información Geográfica en Bolivia – ZONISIG, en el año 1998 a escala 1:25000

## Ficha técnica

- **Capa original:** `geonode:acceso_7f172aca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 150
- **Extensión WGS84:** `[-69.643947, -18.059989, -67.461333, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acceso_7f172aca`).
[^metadata]: Metadatos de geonode:acceso_7f172aca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acceso_7f172aca/datapackage.json`).
