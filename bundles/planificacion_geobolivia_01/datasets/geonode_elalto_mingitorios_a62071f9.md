---
type: "Dataset"
title: "Ubicación de los Mingitorios Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de los Mingitorios del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/metadata.json"
    title: "Metadatos de geonode:elalto_mingitorios_a62071f9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de los Mingitorios Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_mingitorios_a62071f9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14059
      sha256: "633cd437d49a8a5638a6a8f07525b4018988c14b11f676c9b3153b73697b1f35"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40819
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25441
      sha256: "e66e10c2a6c471d72649c9943646c92de87bc5255eabd67eed3a65deb2501040"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.239804, -16.568023, -68.147929, -16.459916]
---

# Ubicación de los Mingitorios Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de los Mingitorios del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_mingitorios_a62071f9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-68.239804, -16.568023, -68.147929, -16.459916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_mingitorios_a62071f9`).
[^metadata]: Metadatos de geonode:elalto_mingitorios_a62071f9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_mingitorios_a62071f9/datapackage.json`).
