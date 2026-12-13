---
type: "Dataset"
title: "Producción de Locoto en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados y Altiplano Norte del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Yungas del Norte, hacia el sur-este, colindando con munici…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_locoto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_locoto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/metadata.json"
    title: "Metadatos de geonode:locoto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Locoto en el Departamento de La Paz"
    alt_label:
      - "geonode:locoto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_locoto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_locoto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 688094
      sha256: "5655a7597f0333beb629bacd1df8d19e99b0ffd76c5d5c700bfdac11c4d4dd66"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_locoto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1654768
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_locoto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144489
      sha256: "58a806cf75b6d9d2d5efaa336b98221a3916f98eac516580c303be605de1d3ac"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250214, -17.312575, -66.732113, -13.950867]
---

# Producción de Locoto en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados y Altiplano Norte del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Yungas del Norte, hacia el sur-este, colindando con municipios productores de la zona de los Valles Cerrados (sur-este). Los municipios de Ayata, Palca, Inquisivi y Cairoma son los mas representativos en la producción de locoto, hacen el 78% de la producción total. La producción del municipio de Ayata es importante debido a que alcanza al 36% de producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:locoto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_locoto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_locoto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-69.250214, -17.312575, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_locoto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_locoto`).
[^metadata]: Metadatos de geonode:locoto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_locoto/datapackage.json`).
