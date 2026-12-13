---
type: "Dataset"
title: "Proyectos Monitoreados la Gestión 2017 FONADIN_ Bolivia"
description: "Esta cobertura geográfica muestra la localización de los proyectos monitoreados durante la gestión 2017 en dos regiones: Yungas de La Paz y Trópico de Cochabamba, los tipos son: Apícola, Avícola, Cable Vía, Café, Infraestructura, Maracuya, Piña y Piscícola. La ubicación de los proyectos es referenc…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/metadata.json"
    title: "Metadatos de geonode:proyecto_monitoreados_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Monitoreados la Gestión 2017 FONADIN_ Bolivia"
    alt_label:
      - "geonode:proyecto_monitoreados_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5419
      sha256: "5c9c0460ae2f892d975cc74e46622971a6316a54da246332fd57a8a444c4ddaa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8194
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20189
      sha256: "14f18f42d07ffec9d08eed4a79e2b7736a00d719e355663d5e8ca1688fdc8507"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.748965, -17.097147, -64.721852, -15.888038]
---

# Proyectos Monitoreados la Gestión 2017 FONADIN_ Bolivia

Esta cobertura geográfica muestra la localización de los proyectos monitoreados durante la gestión 2017 en dos regiones: Yungas de La Paz y Trópico de Cochabamba, los tipos son: Apícola, Avícola, Cable Vía, Café, Infraestructura, Maracuya, Piña y Piscícola. La ubicación de los proyectos es referencial considerando que los proyectos tienen varias parcelas y áreas de acción, publicado el 2 de Marzo de 2018, información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `geonode:proyecto_monitoreados_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-67.748965, -17.097147, -64.721852, -15.888038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_monitoreados_2017`).
[^metadata]: Metadatos de geonode:proyecto_monitoreados_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_monitoreados_2017/datapackage.json`).
