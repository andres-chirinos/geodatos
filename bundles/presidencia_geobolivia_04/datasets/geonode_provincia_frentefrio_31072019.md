---
type: "Dataset"
title: "Alerta Meteoreológica en Provincias mes Agosto_ Bolivia 2019"
description: "El mapa muestra las 33 provincias de 4 departamentos con alerta meteorológica donde se pronostica el ingreso de un frente frío al territorio nacional, que ocasionará descensos bruscos de temperatura (entre 9º C y 12º C) a ocurrir entre el día Jueves 01 hasta el día domingo 04 de agosto, también pro…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/metadata.json"
    title: "Metadatos de geonode:provincia_frentefrio_31072019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alerta Meteoreológica en Provincias mes Agosto_ Bolivia 2019"
    alt_label:
      - "geonode:provincia_frentefrio_31072019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2221650
      sha256: "64ddd582552e7322d13e1686b94a72a968657bfb807664deeb61341a19753bda"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5403337
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 211446
      sha256: "d7511685e1cd2f5558ce2120581365334e6c1f8474c8d8e94b2e9e068f498342"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.562182, -22.882762, -58.870367, -11.927806]
---

# Alerta Meteoreológica en Provincias mes Agosto_ Bolivia 2019

El mapa muestra las 33 provincias de 4 departamentos con alerta meteorológica donde se pronostica el ingreso de un frente frío al territorio nacional, que ocasionará descensos bruscos de temperatura (entre 9º C y 12º C) a ocurrir entre el día Jueves 01 hasta el día domingo 04 de agosto, también probabilidad de heladas desde el día viernes 02 hasta el día domingo 04 de agosto en: Los Valles de Tarija, Chuquisaca y Santa Cruz, el Nivel de Amenaza Meteorológica es NARANJA: Son fenómenos no habituales y con cierto grado de peligro para las actividades usuales del ser humano. Los departamentos y provincias son: Tarija (provincias Gran Chaco, Arce, Cercado, Mendez, Avilez y O' Connor), Chuquisaca (Luis Calvo, Hernando Siles, Azurduy, Tomina, Nor Cinti, Sur Cinti, Yamparaez, Zudañez y Boeto), Santa Cruz (Cordillera, Vallegrande, Florida, Ichilo, Santiesteban, Ibañez, Chiquitos, Warnes, Sara, Guarayos, Ñuflo de Chavez y Velasco), Beni (Moxos, Ballivian, Cercado, Yacuma, Marban y Mamoré). Información obtenida del Servicio Nacional de Meteorología e Hidrología a fecha 30 de julio del 2019.

## Ficha técnica

- **Capa original:** `geonode:provincia_frentefrio_31072019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-67.562182, -22.882762, -58.870367, -11.927806]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia_frentefrio_31072019`).
[^metadata]: Metadatos de geonode:provincia_frentefrio_31072019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_frentefrio_31072019/datapackage.json`).
