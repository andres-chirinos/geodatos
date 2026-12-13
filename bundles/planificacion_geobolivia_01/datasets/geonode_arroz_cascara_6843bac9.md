---
type: "Dataset"
title: "Producción de Arroz con Cáscara en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica los municipios de la zona de la Amazonia, seguido por la zona centro y norte de la zona de los Yungas del Norte. De l…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/metadata.json"
    title: "Metadatos de geonode:arroz_cascara_6843bac9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Arroz con Cáscara en el Departamento de La Paz"
    alt_label:
      - "geonode:arroz_cascara_6843bac9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 569943
      sha256: "89c7b74ab1d81d66e0a3bd6334fd758cdc9857b03569986c56815937fb66ec0b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1493297
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100875
      sha256: "466184234181c69cc453734325bb214c9121a77d71ceba674ecc3f93cde9cd79"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Arroz con Cáscara en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica los municipios de la zona de la Amazonia, seguido por la zona centro y norte de la zona de los Yungas del Norte. De los 17 municipios productores de arroz, 8 sobresalen en la producción, haciendo el 93% de la producción (Teoponte, Guanay, San buenaventura, Alto Beni, Ixiamas, Apolo, Palos Blancos, Mapiri).

## Ficha técnica

- **Capa original:** `geonode:arroz_cascara_6843bac9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arroz_cascara_6843bac9`).
[^metadata]: Metadatos de geonode:arroz_cascara_6843bac9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_cascara_6843bac9/datapackage.json`).
