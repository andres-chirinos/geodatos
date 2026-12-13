---
type: "Dataset"
title: "Producción de Chirimoya en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados. Se identifican dos zonas de mayor producción de esta fruta, por un lado, se ubica al sur-este de la zona de los Yungas del Norte y nor-este de la zona de los Valles Cerrados. Por…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/metadata.json"
    title: "Metadatos de geonode:chirimoya_6388830a70142faad03ced7e612a4a13_80108bec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Chirimoya en el Departamento de La Paz"
    alt_label:
      - "geonode:chirimoya_6388830a70142faad03ced7e612a4a13_80108bec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 658580
      sha256: "e133acca2c0afaff687500af5462445245e2556bf1674dedda96db76463a2986"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1729066
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114400
      sha256: "acd36de8ba62b27b5c1918a6758ceb6f7fcc5c23ed11b8e2c8ceab269d2b8faf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Chirimoya en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados. Se identifican dos zonas de mayor producción de esta fruta, por un lado, se ubica al sur-este de la zona de los Yungas del Norte y nor-este de la zona de los Valles Cerrados. Por otro lado, zonas potenciales de producción se ubican al oeste de la zona de los Yungas del Norte y nor-oeste de la zona de los Valles Cerrados. La producción de los municipios de Cairoma, Sorata, Cajuata, Tacacoma y Ayata representan el 85% a nivel departamental. Los principales municipios productores de Chirimoya en el departamento son Cairoma y Sorata, alcanzando el 69% de la producción.

## Ficha técnica

- **Capa original:** `geonode:chirimoya_6388830a70142faad03ced7e612a4a13_80108bec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec`).
[^metadata]: Metadatos de geonode:chirimoya_6388830a70142faad03ced7e612a4a13_80108bec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_6388830a70142faad03ced7e612a4a13_80108bec/datapackage.json`).
