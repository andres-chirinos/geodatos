---
type: "Dataset"
title: "Plantilla para visualización de los 339 municipios de Bolivia_ 2018"
description: "La presente plantilla trata de mostrar los 339 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 2015 y se complemento con información de la Ex - Comisión Interministerial de Límites (EX-COMLIT) del año 1995, para cerrar algunos sectores como ser;…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/metadata.json"
    title: "Metadatos de geonode:municipio_geo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantilla para visualización de los 339 municipios de Bolivia_ 2018"
    alt_label:
      - "geonode:municipio_geo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7431643
      sha256: "a9238cd1e014298a2811b4eed90c926cabf167cdbe4df6a13ba88968a566c711"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19791630
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1090094
      sha256: "0860ff3e59e12659a2f0c66caaef0318c55bd4a14394d4567b1ecdc27265bcbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Plantilla para visualización de los 339 municipios de Bolivia_ 2018

La presente plantilla trata de mostrar los 339 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 2015 y se complemento con información de la Ex - Comisión Interministerial de Límites (EX-COMLIT) del año 1995, para cerrar algunos sectores como ser; lagos y salares. Este trabajo fue realizado por GeoBolivia y puesto a disposición al público, cabe mencionar que esta plantilla de municipios no tiene ningún valor jurídico legal, que los límites políticos administrativos solo son de carácter referencial y principalmente es solo de visualización de dato.

## Ficha técnica

- **Capa original:** `geonode:municipio_geo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_geo`).
[^metadata]: Metadatos de geonode:municipio_geo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_geo/datapackage.json`).
