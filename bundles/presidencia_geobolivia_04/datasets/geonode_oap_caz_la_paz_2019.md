---
type: "Dataset"
title: "Zonas Productoras de Caña de Azúcar San Buenaventura - Departamento de La Paz, Bolivia 2019"
description: "El mapa muestra las áreas de cultivo de caña de azúcar identificado en el Municipio de San Buenaventura del Departamento de La Paz. Este trabajo fue realizado con uso de imágenes satelitales y monitoreos de campo, a escala. 1:50.000, consolidando información de años 2017, 2018. Información del Obse…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/metadata.json"
    title: "Metadatos de geonode:oap_caz_la_paz_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Productoras de Caña de Azúcar San Buenaventura - Departamento de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:oap_caz_la_paz_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46729
      sha256: "42b4f20d5e0d33bea4b4859d8c5816198c386176332a7da0f00d7bc2fd34af4f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93233
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52710
      sha256: "4d5ee4156dd6a5322de7a6655556d5ec5c1ebac234d483c802f6bcd2842f51f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.785507, -14.425625, -67.549679, -14.180997]
---

# Zonas Productoras de Caña de Azúcar San Buenaventura - Departamento de La Paz, Bolivia 2019

El mapa muestra las áreas de cultivo de caña de azúcar identificado en el Municipio de San Buenaventura del Departamento de La Paz. Este trabajo fue realizado con uso de imágenes satelitales y monitoreos de campo, a escala. 1:50.000, consolidando información de años 2017, 2018. Información del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural de Tierras, a fecha 04 octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:oap_caz_la_paz_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.785507, -14.425625, -67.549679, -14.180997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oap_caz_la_paz_2019`).
[^metadata]: Metadatos de geonode:oap_caz_la_paz_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oap_caz_la_paz_2019/datapackage.json`).
