---
type: "Dataset"
title: "Estaciones de almacén de petroleo en el departamento de Tarija (2012)"
description: "Información geoespacial de la distribución de las estaciones de almacenamiento de gas y petroleo de YPFB en las ciudades de Tarija, Yacuiba, Villamontes, Bermejo y Villazón del departamento de Tarija, garantizando el abastecimiento del manejo interno de carburantes y así poder contar con un adecuad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/metadata.json"
    title: "Metadatos de geonode:estacionesalmacen_8392d0fc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de almacén de petroleo en el departamento de Tarija (2012)"
    alt_label:
      - "geonode:estacionesalmacen_8392d0fc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3378
      sha256: "aad0fb9d2544d2755d06c280feaead08c4e5e76bb444bd9f3ca60acf8b18837c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1895
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19288
      sha256: "fb91cbb93c50b6329a398f574d80857b7cd3fd951542eeb92475c080934a327b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.771259, -22.029677, -63.471154, -21.287935]
---

# Estaciones de almacén de petroleo en el departamento de Tarija (2012)

Información geoespacial de la distribución de las estaciones de almacenamiento de gas y petroleo de YPFB en las ciudades de Tarija, Yacuiba, Villamontes, Bermejo y Villazón del departamento de Tarija, garantizando el abastecimiento del manejo interno de carburantes y así poder contar con un adecuado stock de seguridad; abastecimiento que debe regirse bajo el principio de continuidad. Elaborado por el Ministerio de Hidrocarburos y Energía por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia", que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) y secundarias (Instituciones públicas y privadas), en el año 2012 a escala 1:500000.

## Ficha técnica

- **Capa original:** `geonode:estacionesalmacen_8392d0fc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.771259, -22.029677, -63.471154, -21.287935]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesalmacen_8392d0fc`).
[^metadata]: Metadatos de geonode:estacionesalmacen_8392d0fc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesalmacen_8392d0fc/datapackage.json`).
