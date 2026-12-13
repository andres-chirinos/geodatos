---
type: "Dataset"
title: "Mapa Puentes y Pasarelas Municipio del El Alto 2015"
description: "La información geográfica muestra la ubicación y característica de los Puentes y Pasarelas del Municipio del El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información obtenida del Altas Geográfico del Municipio de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/metadata.json"
    title: "Metadatos de geonode:elalto_puentes_pasarelas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Puentes y Pasarelas Municipio del El Alto 2015"
    alt_label:
      - "geonode:elalto_puentes_pasarelas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5416
      sha256: "7053fc5e9daafe8fd5fe43d69298cf15f25175b59dba851013e8f784cc99e0e2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7099
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18397
      sha256: "53cd501376524e9a05cdd0c93e6de59563e6ee61b8c678799dbb6291e9444b44"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.178603, -16.550261, -68.162356, -16.501797]
---

# Mapa Puentes y Pasarelas Municipio del El Alto 2015

La información geográfica muestra la ubicación y característica de los Puentes y Pasarelas  del Municipio del El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_puentes_pasarelas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.178603, -16.550261, -68.162356, -16.501797]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_puentes_pasarelas`).
[^metadata]: Metadatos de geonode:elalto_puentes_pasarelas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_puentes_pasarelas/datapackage.json`).
