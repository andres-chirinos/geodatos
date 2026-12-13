---
type: "Dataset"
title: "Sistemas Gas Oil, Bolivia (2014)"
description: "Localización de los sistemas eléctricos Aislados basados en generadores Gas Oil, con asignación Diésel, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con información de Nombre del Operador, Localidad, Litros de Asignación de Diésel , Potencia Instalada y Número de Usuario…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/metadata.json"
    title: "Metadatos de geonode:sistemas_gas_oil_2014_942414f3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas Gas Oil, Bolivia (2014)"
    alt_label:
      - "geonode:sistemas_gas_oil_2014_942414f3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3579
      sha256: "a28d87c1a019c6b4256fa0c5b60e9987df7a5a8d18b95a6a82eced9b597e0981"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4622
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21021
      sha256: "79d6ab0cbdda472656818301b89d7e1c33140f7cbf5c4b27bca773e21df472d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -16.613213, -60.967183, -10.537381]
---

# Sistemas Gas Oil, Bolivia (2014)

Localización de los sistemas eléctricos Aislados basados en generadores Gas Oil, con asignación Diésel, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con información de Nombre del Operador, Localidad, Litros de Asignación de Diésel , Potencia Instalada y Número de Usuarios Residenciales, para el 2014.

## Ficha técnica

- **Capa original:** `geonode:sistemas_gas_oil_2014_942414f3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.762551, -16.613213, -60.967183, -10.537381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistemas_gas_oil_2014_942414f3`).
[^metadata]: Metadatos de geonode:sistemas_gas_oil_2014_942414f3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistemas_gas_oil_2014_942414f3/datapackage.json`).
