---
type: "Dataset"
title: "Centros de Acopio para la Campaña Solidaria por la Chiquitania, Defensoría del Pueblo Bolivia (2019)"
description: "La Defensoría del Pueblo reforzó la campaña de solidaridad que inició para recolectar ayuda humanitaria para las comunidades afectadas por los incendios forestales en la Chiquitania y habilitó centros de acopio en sus 17 oficinas en todo el país, en los nueve departamentos y en las ocho coordinacio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/metadata.json"
    title: "Metadatos de geonode:centro_acopio_defensoriapueblo2019_ef71099c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Acopio para la Campaña Solidaria por la Chiquitania, Defensoría del Pueblo Bolivia (2019)"
    alt_label:
      - "geonode:centro_acopio_defensoriapueblo2019_ef71099c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6051
      sha256: "660d48a7005cc83b7fb3dea663f6ee2ac39b04eca6ee78dbfd962fd5352b16dd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10443
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19549
      sha256: "c4f555a430b19be13df063c0f4e40b4f56f0e9a8c2d8dc3fd42edf38d8eb4da5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.752606, -22.018265, -57.797358, -10.999382]
---

# Centros de Acopio para la Campaña Solidaria por la Chiquitania, Defensoría del Pueblo Bolivia (2019)

La Defensoría del Pueblo reforzó la campaña de solidaridad que inició para recolectar ayuda humanitaria para las comunidades afectadas por los incendios forestales en la Chiquitania y habilitó centros de acopio en sus 17 oficinas en todo el país, en los nueve departamentos y en las ocho coordinaciones regionales de: El Alto, Caranavi, Chapare, Llallagua, Monteagudo, Yacuiba, Riberalta y Puerto Suárez. También se sumaron a la campaña las empresas estatales BOA, YPFB, AGETIC, ENTEL, Scouts Bolivia entre otras. Los artículos que se requieren son barbijos, colirio o gotas para los ojos, sombreros de ala ancha con cuellera, lentes de protección visual, vendas, gasas, botellas de agua de 2 litros, leche fresca de un litro o en leche en polvo, guantes y linternas, estos artículos serán recolectados hasta el 30 de agosto del presente. Información obtenida por la Defensoría del Pueblo y georeferenciada por GeoBolivia en fecha 26 de agosto del 2019.

## Ficha técnica

- **Capa original:** `geonode:centro_acopio_defensoriapueblo2019_ef71099c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.752606, -22.018265, -57.797358, -10.999382]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centro_acopio_defensoriapueblo2019_ef71099c`).
[^metadata]: Metadatos de geonode:centro_acopio_defensoriapueblo2019_ef71099c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acopio_defensoriapueblo2019_ef71099c/datapackage.json`).
