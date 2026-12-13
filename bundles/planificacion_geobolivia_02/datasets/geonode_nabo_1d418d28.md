---
type: "Dataset"
title: "Producción de Nabo en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados. Pero, existe una faja…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/metadata.json"
    title: "Metadatos de geonode:nabo_1d418d28 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Nabo en el Departamento de La Paz"
    alt_label:
      - "geonode:nabo_1d418d28"
      - "geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 807831
      sha256: "db3635406b78008c8d4290c0bd3019eed70e5ade0af04964966559a53a75723a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2148544
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 182663
      sha256: "5a5d8812bcd274f1c83f3a3142beda78cddf2d38fd18a1cedf55e735e4ef83af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.036635, -66.732113, -14.922]
---

# Producción de Nabo en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados. Pero, existe una faja de municipios que están distribuidos desde la zona de los Yungas del Norte (centro), Valles Cerrados (centro) hasta municipios de la zona del Altiplano Central (nor-este).

## Ficha técnica

- **Capa original:** `geonode:nabo_1d418d28`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-69.468839, -18.036635, -66.732113, -14.922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nabo_1d418d28`).
[^metadata]: Metadatos de geonode:nabo_1d418d28 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nabo_1d418d28/datapackage.json`).
