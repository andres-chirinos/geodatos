---
type: "Dataset"
title: "Comunidades que cultivan piña (2022)"
description: "Información geoespacial de las comunidades que cultivan piña en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/metadata.json"
    title: "Metadatos de geonode:pina_comunidad_6aa06a11 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades que cultivan piña (2022)"
    alt_label:
      - "geonode:pina_comunidad_6aa06a11"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 127240
      sha256: "429893e472ae3e02ca574409584e3dcbe86768cbe42bbf2fbe253107117b3451"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 764262
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127602
      sha256: "3fd8f283edaa73ebd6a0cf7158d1d5d1761b8f2f23837ff74ba9a3c2674ec4a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.480492, -22.393191, -58.341389, -9.849204]
---

# Comunidades que cultivan piña (2022)

Información geoespacial de las comunidades que cultivan piña en el territorio nacional. Dato obtenido del geoportal del Observatorio Agroambiental Productivo en noviembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:pina_comunidad_6aa06a11`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1427
- **Extensión WGS84:** `[-69.480492, -22.393191, -58.341389, -9.849204]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pina_comunidad_6aa06a11`).
[^metadata]: Metadatos de geonode:pina_comunidad_6aa06a11 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pina_comunidad_6aa06a11/datapackage.json`).
